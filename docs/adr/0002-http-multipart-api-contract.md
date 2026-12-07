# ADR-0002: Use an HTTP multipart API for questions and CSV files

- **Status:** Accepted (implemented)
- **Recorded:** 2026-11-21
- **Decision area:** Frontend/backend contract

## Context

Users submit text together with zero or more CSV files. The frontend and
backend are separate applications, so they need a transport format that
supports both fields and file uploads.

## Decision

Use `POST /api/ask` with `multipart/form-data`. The request contains a
required `question`, repeatable `files` uploads, and an `include_samples`
boolean. Return a JSON object containing `answer`, `files`, and `rows_loaded`.

Expose FastAPI's `/docs` and `/openapi.json` for API inspection. Customize the
OpenAPI schema so the repeatable file field is represented as binary uploads.

## Consequences

- A browser-facing client can submit text and files in one request.
- The contract is inspectable and can be exercised independently of the UI.
- Upload handling and request limits belong to the backend.
- The API response includes simple dataset metadata as well as the answer.
- File upload behavior must be represented correctly in the generated schema
  to make the Swagger UI practical.

## Evidence in the current implementation

- The route and fields are defined in `backend/app/main.py`.
- The frontend builds multipart fields in `frontend/app.py`.
- `custom_openapi()` updates the files schema in the API description.
