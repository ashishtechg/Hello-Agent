# Hello Agent

This repository contains the Hello Agent project documentation. The
implementation is maintained in the backend and frontend directories:

- [Backend API and LangChain agent](./backend/README.md)
- [Streamlit frontend](./frontend/README.md)

## Documentation

- [Changelog](./CHANGELOG.md)
- [Technical architecture and implementation](./docs/architecture.md)
- [Hello Agent: a plain-language guide](./docs/hello-agent-for-everyone.md)
- [Build for Prod — Assignment checklist](./docs/build-for-prod-assignment-checklist.md)
- [Hello Agent business requirements](./docs/business-requirements.md)
- [Specification-driven development](./docs/specification-driven-development.md)
- [Architecture decision records](./docs/adr/README.md)
- [Development learnings](./learnings/README.md)

The architecture guide describes how the current code works, including the
request flow, CSV matching, agent and model responsibilities, API contract,
configuration, and practical limitations.

## Continuous integration

GitHub Actions runs backend tests, frontend tests, Python compile checks, and
local Markdown link validation on pushes and pull requests targeting `dev` or
`main`. The Markdown check covers repository documentation, including
`docs/` and `Enterprise/`.
