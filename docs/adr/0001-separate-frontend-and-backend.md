# ADR-0001: Separate the frontend and backend

- **Status:** Accepted (implemented)
- **Recorded:** 2026-11-21
- **Decision area:** Application boundaries

## Context

Hello Agent needs a chat interface for CSV users and a server-side component
for validating files, preparing data, and calling a language model. Those
responsibilities have different dependencies and runtime needs.

## Decision

Keep the user interface and question-answering API as separate applications:

- A Streamlit application in `frontend/` handles the chat experience and
  sends requests over HTTP.
- A FastAPI application in `backend/` owns CSV processing, row retrieval,
  agent execution, and the model-provider call.

The frontend does not call the model provider directly. Its backend URL is
configured with `BACKEND_API_URL`.

## Consequences

- The interface and API have a clear boundary and can be run and tested
  independently.
- Model credentials stay on the backend rather than in the UI request path.
- The frontend depends on the API contract and needs to report connection and
  HTTP errors.
- Deployments must configure and operate both applications.

## Evidence in the current implementation

- `frontend/app.py` sends the question and selected CSVs to `/api/ask`.
- `backend/app/main.py` exposes the FastAPI endpoints.
- The dependencies are maintained separately in
  `frontend/requirements.txt` and `backend/requirements.txt`.
