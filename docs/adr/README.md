# Hello Agent architecture decision records

This directory records the architectural decisions reflected in the current
Hello Agent implementation. The records are numbered in dependency order:
application boundaries first, then data flow, retrieval, model use, and
operational behavior.

The sequence is a documentation order, not a claim about the exact historical
date on which each decision was made. These ADRs were reconstructed from the
current code and project documentation. Each record describes the
implemented behavior; it does not imply that alternatives were formally
evaluated at the time.

## Current decisions

| ADR | Decision | Status |
|---|---|---|
| [0001](0001-separate-frontend-and-backend.md) | Separate Streamlit UI and FastAPI backend | Accepted |
| [0002](0002-http-multipart-api-contract.md) | Use an HTTP multipart request for questions and CSV uploads | Accepted |
| [0003](0003-request-scoped-csv-processing.md) | Validate and process CSV datasets in memory per request | Accepted |
| [0004](0004-keyword-based-retrieval.md) | Retrieve rows with deterministic keyword overlap | Accepted |
| [0005](0005-narrow-agent-tool-boundary.md) | Give the agent a narrow CSV-search tool | Accepted |
| [0006](0006-short-circuit-no-match.md) | Return a fixed fallback before creating the agent when no rows match | Accepted |
| [0007](0007-openai-compatible-model-configuration.md) | Configure an OpenAI-compatible model through environment variables | Accepted |
| [0008](0008-offload-blocking-agent-call.md) | Run the synchronous agent call in a thread pool | Accepted |
| [0009](0009-independent-question-turns.md) | Keep displayed chat history out of subsequent backend requests | Accepted |
| [0010](0010-shared-demo-access-and-local-rate-limit.md) | Protect the API with a shared demo code and in-memory per-client rate limit | Accepted |

## Scope and maintenance

These decisions describe the current local-demo product baseline. They are
not production-readiness approvals. Update the relevant ADR when an
architectural decision changes; add a new numbered record when a new
decision supersedes or extends the current design.

For the detailed system flow and API contract, see the
[technical architecture](../architecture.md).
