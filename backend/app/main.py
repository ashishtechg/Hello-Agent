import hmac
import math
import os
import threading
import time
from collections import deque
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from fastapi import FastAPI, File, Form, Header, HTTPException, UploadFile
from fastapi.openapi.utils import get_openapi
from starlette.concurrency import run_in_threadpool

from app.agent import answer_question
from app.csv_data import combine_datasets, load_sample_datasets

load_dotenv(Path(__file__).resolve().parents[1] / ".env")
load_dotenv(Path(__file__).resolve().parents[2] / ".env")

app = FastAPI(title="Hello Agent API", version="1.0.0")

ASK_RATE_LIMIT_PER_MINUTE = 5
ASK_RATE_WINDOW_SECONDS = 60


class InMemoryRateLimiter:
    def __init__(self, limit: int, window_seconds: int) -> None:
        self.limit = limit
        self.window_seconds = window_seconds
        self._requests: dict[str, deque[float]] = {}
        self._lock = threading.Lock()

    def retry_after(self, client_key: str) -> int | None:
        now = time.monotonic()
        cutoff = now - self.window_seconds
        with self._lock:
            for key, timestamps in list(self._requests.items()):
                while timestamps and timestamps[0] <= cutoff:
                    timestamps.popleft()
                if not timestamps:
                    del self._requests[key]

            timestamps = self._requests.setdefault(client_key, deque())
            if len(timestamps) >= self.limit:
                return max(1, math.ceil(self.window_seconds - (now - timestamps[0])))

            timestamps.append(now)
        return None

    def reset(self) -> None:
        with self._lock:
            self._requests.clear()


ask_rate_limiter = InMemoryRateLimiter(
    limit=ASK_RATE_LIMIT_PER_MINUTE,
    window_seconds=ASK_RATE_WINDOW_SECONDS,
)


def verify_demo_access(authorization: str | None) -> None:
    expected_code = os.getenv("DEMO_ACCESS_CODE")
    if not expected_code:
        raise HTTPException(
            status_code=503,
            detail="The backend demo access code is not configured.",
        )

    scheme, separator, supplied_code = (authorization or "").partition(" ")
    if (
        not separator
        or scheme.lower() != "bearer"
        or not hmac.compare_digest(
            supplied_code.encode("utf-8"),
            expected_code.encode("utf-8"),
        )
    ):
        raise HTTPException(
            status_code=401,
            detail="A valid demo access code is required.",
            headers={"WWW-Authenticate": "Bearer"},
        )


def custom_openapi() -> dict[str, Any]:
    if app.openapi_schema:
        return app.openapi_schema

    schema = get_openapi(
        title=app.title,
        version=app.version,
        routes=app.routes,
    )
    request_schema_ref = schema["paths"]["/api/ask"]["post"]["requestBody"][
        "content"
    ]["multipart/form-data"]["schema"]["$ref"]
    request_schema_name = request_schema_ref.rsplit("/", 1)[-1]
    files_schema = schema["components"]["schemas"][request_schema_name]["properties"][
        "files"
    ]
    files_schema["items"] = {"type": "string", "format": "binary"}

    app.openapi_schema = schema
    return schema


app.openapi = custom_openapi


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/ask")
async def ask(
    question: str = Form(...),
    files: list[UploadFile] = File(default=[]),
    include_samples: bool = Form(default=False),
    authorization: str | None = Header(default=None),
) -> dict[str, object]:
    verify_demo_access(authorization)

    retry_after = ask_rate_limiter.retry_after("global")
    if retry_after is not None:
        raise HTTPException(
            status_code=429,
            detail="Too many requests. Please wait before asking again.",
            headers={"Retry-After": str(retry_after)},
        )

    cleaned_question = question.strip()
    if not cleaned_question:
        raise HTTPException(status_code=422, detail="Question cannot be empty.")

    try:
        sample_datasets = load_sample_datasets() if include_samples else {}
        uploads: list[tuple[str, bytes]] = []
        for upload in files:
            filename = upload.filename or ""
            content = await upload.read(5 * 1024 * 1024 + 1)
            uploads.append((filename, content))
        datasets = combine_datasets(sample_datasets, uploads)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error

    if not datasets:
        raise HTTPException(
            status_code=400,
            detail="Upload one or more CSV files or enable the sample datasets.",
        )
    if not (
        os.getenv("OPENROUTER_API_KEY") or os.getenv("OPENAI_API_KEY")
    ):
        raise HTTPException(
            status_code=503,
            detail="Configure OPENROUTER_API_KEY or OPENAI_API_KEY in the backend environment.",
        )

    row_count = sum(len(dataframe) for dataframe in datasets.values())
    answer = await run_in_threadpool(answer_question, cleaned_question, datasets)
    return {
        "answer": answer,
        "files": list(datasets),
        "rows_loaded": row_count,
    }
