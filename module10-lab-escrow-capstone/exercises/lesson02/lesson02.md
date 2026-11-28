# Exercise 10.2 — Build the independent event projector and verifier

**Textbook:** [Build the independent event projector and verifier](../../lesson02-indexer-and-reconciliation.md)

## Prerequisites and starting state

Complete your contract checkpoint and Lesson 10.2. Your own stable contract/getter/event specification is the integration input. Create a new database per isolated experiment and retain the actual manifest from your local deployment.

## A — Predict

The same Withdrawn log is delivered twice. Compare a projector that deduplicates before applying effects with one that subtracts owner credit on every delivery. Explain why unique journal rows alone do not settle the question.

## B — Implement and verify

Write `indexer.py` and `test_indexer.py` using Python standard-library RPC/JSON/SQLite. Accept explicit endpoint, manifest and database paths. Validate deployment, query bounded ranges, decode the four exact event schemas, preserve raw evidence/identity/order, apply valid state transitions, persist uint256 amounts losslessly, and commit journal/projection/checkpoint atomically.

Test duplicate/conflicting logs, empty ranges, a uint256-sized amount, malformed data, impossible transition, injected batch failure with retry and replaced suffix under a retained deployment. Create fixtures yourself from recorded local evidence or clearly labeled synthetic schema values; no hidden fixture download is required. Compare at least one live local projection with pinned contract getters, including individual owner credits and aggregate totals. Include CLI usage and command mutation boundaries in `design.md`.

Then reset the node fully and show stale-creation refusal before importing or writing. Keep this separate from suffix recovery. Display indexed height/hash and meaningful mismatch/error messages.

## C — Explain and submit

Which errors call for stopping, retrying a read, rebuilding under verified deployment, or rejecting stale identity? Save code/tests/fixtures plus `lesson02-answers.md` with original predictions and observed results. Prerequisites: §10.2.1 identity, §10.2.2 schema, §10.2.3 semantics, §10.2.4 persistence and §10.2.5 recovery/verification, built on Modules 08–09.

**Status:** Not submitted
