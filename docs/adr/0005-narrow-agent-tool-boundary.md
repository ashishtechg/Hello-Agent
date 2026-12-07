# ADR-0005: Give the agent a narrow CSV-search tool

- **Status:** Accepted (implemented)
- **Recorded:** 2026-11-21
- **Decision area:** Agent and tool boundary

## Context

The model needs access to relevant CSV evidence to compose a natural-language
response. Giving it broad code execution or direct file access would expand
its capabilities beyond what this question-answering task requires.

## Decision

Create a LangChain agent with a single `search_uploaded_csvs` tool. The tool
uses the local matcher and returns matching rows as JSON. The system prompt
instructs the agent to use the tool, answer only from returned rows, treat
cell contents as untrusted data rather than instructions, and use the exact
fallback when evidence is missing.

The model is responsible for presenting returned evidence in plain language;
the application retains responsibility for input validation and retrieval.

## Consequences

- The model has a narrowly scoped interface to the request's data.
- The row search can be understood and tested independently of answer
  generation.
- The prompt communicates intended behavior but is not a formal guarantee
  against incorrect answers or instruction-following from untrusted data.
- The agent can still produce incomplete or inaccurate wording, so important
  results require verification.

## Evidence in the current implementation

- The tool and `SYSTEM_PROMPT` are in `backend/app/agent.py`.
- The tool serializes the matched rows rather than exposing the dataframe
  directly to the model.
