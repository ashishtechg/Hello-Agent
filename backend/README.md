# Hello Agent API

FastAPI backend for the Hello Agent CSV FAQ app. It accepts one or more CSVs,
loads them into Pandas dataframes, and uses a LangChain agent to answer
questions from matching rows only. A small, safe search tool is used instead
of a Python execution tool.

## Run locally

From this directory, create a virtual environment, install dependencies, and
copy `.env.example` to `.env`. Add an OpenRouter or OpenAI API key to `.env`.
The backend also checks the workspace root `.env` for an existing key.
Set `DEMO_ACCESS_CODE` to a long, unique value; `/api/ask` fails closed when
it is missing. The Streamlit UI asks each visitor for this shared demo code
and sends it to the API over HTTPS.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

The health endpoint is `http://localhost:8000/health`; interactive API docs
are at `http://localhost:8000/docs`.

## API

`POST /api/ask` accepts multipart form fields:

- `question`: the user's question.
- `files`: zero or more CSV file uploads (select files with the Swagger UI file
  picker; up to 10 files, 5 MB and 10,000 rows each).
- `include_samples`: optionally include the four CSV examples in `data/`.

An uploaded CSV replaces a sample file with the same filename. The response
includes the answer, dataset filenames, and total row count. The backend never
executes code from a question or CSV cell.

The `/api/ask` endpoint allows at most five requests total across all visitors
per backend process in a rolling 60-second window. Excess requests receive
HTTP 429 and a `Retry-After` header. The limit is intentionally global because
the Streamlit frontend calls the API server-to-server, so the backend cannot
reliably identify each browser visitor by IP. This limiter is in memory: it
resets on restart, is not shared across worker processes or instances, and is
not a substitute for a shared rate-limit store or provider spending controls.

## Public demo safeguards

For a Render deployment:

1. Set `DEMO_ACCESS_CODE` and the model provider key as backend environment
   variables. Generate a long random demo code and share it separately from
   the public app URL. Rotate it if it is shared beyond the intended audience.
2. Keep the provider key only in the backend environment. Never place it in
   the Streamlit app or repository.
3. Configure provider-side spending limits and alerts in the OpenRouter
   account/key settings. Prefer a hard limit if available; an alert alone
   does not stop usage. Confirm the current limit behavior in OpenRouter
   before relying on it. Free-model use may still be subject to provider
   quotas and availability.
4. Monitor provider usage and hosting usage independently. The app's
   in-memory request limit is not a daily or monthly spend cap.
5. Test the public flow with non-sensitive CSVs. The question and matching
   rows are sent to the configured model provider.

The shared code is a basic barrier for a small demo, not individual identity
or production authentication. All visitors share the same request limit. For
a wider launch, use individual authentication and a shared rate-limit store
or gateway-level controls.

If Swagger UI does not show a file picker, restart the backend to load the
custom multipart OpenAPI schema, then refresh `/docs`.

Run the unit tests with:

```powershell
python -m unittest discover -s tests
```
