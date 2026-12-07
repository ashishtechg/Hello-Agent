# ADR-0003: Process bounded CSV datasets in memory per request

- **Status:** Accepted (implemented)
- **Recorded:** 2026-11-21
- **Decision area:** Dataset lifecycle and validation

## Context

The current product answers questions about small uploaded or bundled CSVs.
It needs to reject unsupported or oversized inputs and does not require
persistent user datasets for the current workflow.

## Decision

Load selected CSVs into Pandas dataframes for each question request. Do not
persist uploaded datasets in a database. Validate uploads on the backend:

- At most 10 uploaded files per request.
- At most 5 MB per file.
- At most 10,000 rows per file.
- Require a `.csv` filename, non-empty content, UTF-8 CSV parsing, and at
  least one data row.

Bundled samples are optional. An uploaded file with the same basename as a
sample replaces that sample for that request.

## Consequences

- Request processing has a simple lifecycle and avoids a dataset-storage
  subsystem.
- Uploads are not retained by the application after the request lifecycle.
- Every request must provide or enable its datasets again.
- The limits make this approach suitable for small files, not large-scale
  persistent data workloads.
- Since matching sample names replace sample content, the effective dataset
  selection is deterministic by filename.

## Evidence in the current implementation

- Validation and dataset assembly are in `backend/app/csv_data.py`.
- File bytes are read and combined in `backend/app/main.py`.
- The API and backend README document the current limits.
