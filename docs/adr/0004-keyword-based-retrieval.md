# ADR-0004: Retrieve CSV rows with keyword overlap

- **Status:** Accepted (implemented)
- **Recorded:** 2026-11-21
- **Decision area:** Retrieval

## Context

The model should answer from relevant CSV rows rather than being given an
entire dataset or relying on its general knowledge. The current datasets are
small enough to scan in memory for each question.

## Decision

Use a local deterministic keyword matcher instead of embeddings or a vector
database. Tokenize the question and each row's column names and values, remove
the configured stop words, score rows by the number of shared terms, and
return at most 40 rows ordered by score. Preserve dataset and row order to
break score ties.

## Consequences

- Retrieval is simple, transparent, and does not require an embedding model,
  vector store, or index lifecycle.
- The matcher can miss synonyms, paraphrases, and wording variations.
- It can return false-positive matches when common terms overlap.
- Relevant rows beyond the 40-row limit are not provided to the agent.
- Retrieval quality is a separate concern from how fluent the generated
  answer sounds.

## Evidence in the current implementation

- `find_relevant_rows()` is implemented in `backend/app/agent.py`.
- The matcher scans dataframe rows and returns ranked row metadata and values.
- `docs/architecture.md` describes the retrieval limitations.
