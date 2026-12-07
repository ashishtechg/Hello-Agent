# ADR-0007: Configure an OpenAI-compatible model through the environment

- **Status:** Accepted (implemented)
- **Recorded:** 2026-11-21
- **Decision area:** Model provider and secrets

## Context

The application needs a chat model for responses, while model selection and
credentials should be configurable outside source code. The backend uses
LangChain's OpenAI-compatible chat model integration.

## Decision

Configure the backend to use `ChatOpenAI` with an OpenAI-compatible endpoint.
Support OpenRouter settings (`OPENROUTER_API_KEY`, optional
`OPENROUTER_MODEL`, `OPENROUTER_BASE_URL`) or OpenAI settings
(`OPENAI_API_KEY`, optional `OPENAI_MODEL`, `OPENAI_BASE_URL`). Prefer the
OpenRouter key when both keys are present. Load local `.env` configuration
from the backend or workspace root.

Keep API keys out of source code and request bodies.

## Consequences

- Provider credentials and model selection can vary by local or deployment
  environment without changing application code.
- The chat-model integration is compatible with OpenAI-style APIs rather than
  exposing provider-specific logic throughout the agent.
- A provider key is needed for matched questions that call the agent.
- Provider availability, terms, privacy, and model behavior remain external
  dependencies.
- The API key check confirms configuration presence, not credential validity
  or provider readiness.

## Evidence in the current implementation

- `_create_chat_model()` selects provider settings in
  `backend/app/agent.py`.
- `.env` files are loaded in `backend/app/main.py`.
- `backend/.env.example` documents supported configuration names.
