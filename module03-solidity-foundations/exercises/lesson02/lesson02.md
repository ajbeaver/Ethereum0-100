# Exercise 3.2 — Types and storage

**Textbook:** [Types and storage](../../lesson02-types-and-storage.md)

## Readiness

Complete Lessons 3.1–3.2. Use a new independent project with standard configuration and local node; do not reuse RecordDemo as your exercise source.

## A — Predict

Predict an unwritten RecordDemo entry's two fields. For an existing amount of 30, predict memory return and persistent amount after simulating and then sending `previewAndBump`. Keep those cases separate.

## B — Implement a different record model

Build `src/ReadingBook.sol` with an internal mapping from ID to a struct containing `uint256 value` and `bool exists`. Expose write, read and preview methods with explicit signatures documented in your submission. A write may replace an existing value. A preview copies a record into memory and returns its value plus one without persisting the increment. A read returns both fields.

Demonstrate a missing record, a saved zero, two independent IDs, replacement of one ID, and an unchanged saved record after preview. Retain observed getters and receipts at stated blocks. Explain why the existence flag is separate from value.

## C — Reason about schema

Why would checking only `amount == 0` make absence, a valid zero and a settled record ambiguous? Compare an existence flag with a reserved Missing enum state; do not claim one is automatically a full application state machine.

## Submission and prerequisite check

Save source/configuration separately and predictions/evidence/design in `lesson02-answers.md`. §3.2.1–2 teaches domains/defaults/record creation, §3.2.3 locations and view/pure, §3.2.4 complete deployment/inspection, §3.2.5 record identity. Choose method names deliberately and document ABI; no untaught test framework is required.

**Status:** Not submitted
