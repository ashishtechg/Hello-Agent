# ADR-0009: Treat each question as an independent turn

- **Status:** Accepted (implemented)
- **Recorded:** 2026-11-21
- **Decision area:** Conversation state

## Context

The Streamlit interface displays a chat transcript, but the backend currently
answers questions using only the submitted question and selected datasets.
Conversation persistence and history-aware retrieval are outside the current
baseline.

## Decision

Keep prior messages in Streamlit session state for display only. For each
submission, send the current question, currently selected uploads, and
`include_samples` flag. Do not include earlier chat turns in the API request
or model context.

## Consequences

- Each question is independent and has a straightforward request contract.
- Users can see a transcript, but follow-up questions do not inherit facts or
  context from earlier turns.
- Adding conversational context later will require an explicit API and
  lifecycle decision, along with limits, privacy considerations, and tests.

## Evidence in the current implementation

- `frontend/app.py` renders prior `st.session_state.messages`.
- The request body is built from the current `question`, selected uploads,
  and `include_samples` value only.
- `docs/architecture.md` describes the stateless question behavior.
