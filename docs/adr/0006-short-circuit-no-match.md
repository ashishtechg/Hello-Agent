# ADR-0006: Return a fixed fallback when retrieval finds no rows

- **Status:** Accepted (implemented)
- **Recorded:** 2026-11-21
- **Decision area:** No-evidence behavior

## Context

When retrieval finds no row matching the original question, there is no
application-provided evidence for the model to use. Sending such a question
to the model could produce an answer from general knowledge and consume an
unnecessary provider call.

## Decision

Before creating the agent, check for matching rows. If none are found, return
the exact response:

`I could not find this information in the uploaded files.`

Do not create a model client or invoke the model in this path.

## Consequences

- The no-match outcome is predictable and can be tested without provider
  access.
- The application avoids an unnecessary model call for questions with no
  lexical matches.
- A relevant row missed by keyword matching also receives the fallback; this
  behavior inherits the limitations described in
  [ADR-0004](0004-keyword-based-retrieval.md).
- The fixed response cannot explain whether the cause was wording or absent
  information.
- The API currently checks for a configured model key before calling
  `answer_question`; therefore the endpoint still requires a key to be
  configured even when a particular question would take the no-match path.

## Evidence in the current implementation

- `answer_question()` performs the pre-check in `backend/app/agent.py`.
- `test_unmatched_question_does_not_create_an_llm` covers the behavior in
  `backend/tests/test_agent.py`.
