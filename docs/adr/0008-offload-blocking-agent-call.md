# ADR-0008: Offload the blocking agent call from the async route

- **Status:** Accepted (implemented)
- **Recorded:** 2026-11-21
- **Decision area:** Request execution

## Context

The FastAPI endpoint is asynchronous because it reads uploaded files, while
the LangChain agent invocation uses a synchronous interface and may wait on a
network model call.

## Decision

Run `answer_question` through Starlette's `run_in_threadpool` from the async
`/api/ask` handler.

## Consequences

- The synchronous agent call does not directly block the async route's event
  loop while waiting for the model.
- The agent function remains synchronous and can be tested directly.
- Work still consumes a thread while the provider call is in progress; this
  choice alone does not provide unlimited concurrency or capacity management.
- Timeouts, rate limits, retries, and workload controls remain separate
  operational concerns.

## Evidence in the current implementation

- `backend/app/main.py` imports `run_in_threadpool` and uses it to call
  `answer_question`.
- `answer_question()` invokes the agent synchronously in
  `backend/app/agent.py`.
