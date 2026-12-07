# ADR-0010: Protect the API with a shared demo code and local rate limit

- **Status:** Accepted (implemented)
- **Recorded:** 2026-11-21
- **Decision area:** Prototype access and request-volume control

## Context

The API can trigger an external model call and is intended to be reachable by
a small set of demo users. The current app does not have individual accounts,
and provider billing controls are managed separately from application code.

## Decision

Require a shared `DEMO_ACCESS_CODE` bearer token for `POST /api/ask`. The
Streamlit UI collects the code in a password-style field and forwards it to
the backend over HTTPS.

Allow at most five authenticated requests total across all visitors per
backend process in a rolling 60-second window, tracked in process memory.
The Streamlit frontend calls the API server-to-server, so the backend cannot
reliably identify each browser visitor by IP. Return HTTP 429 with a
`Retry-After` header when the limit is exceeded. Keep provider spend limits
and alerts in the provider account rather than treating this request limiter
as a billing cap.

## Consequences

- The API fails closed with a configuration error if `DEMO_ACCESS_CODE` is
  missing, and rejects requests with an invalid code.
- Sharing the code gives all holders the same access; it does not identify
  users or support per-user quotas.
- All visitors share the same request bucket, which may throttle legitimate
  users during busy periods.
- The in-memory limiter resets on process restart and is not shared across
  workers/instances.
- Provider-side spend caps, alerts, and provider quotas remain separately
  configured and must be monitored.
- For a wider public launch, use individual authentication and a shared
  rate-limit store or gateway-level controls.

## Evidence in the current implementation

- `DEMO_ACCESS_CODE` verification and the limiter are in
  `backend/app/main.py`.
- The Streamlit code field and bearer header are in `frontend/app.py`.
- Backend and frontend behavior is covered in their respective test suites.
