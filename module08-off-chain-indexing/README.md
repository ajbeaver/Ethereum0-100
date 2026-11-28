# Module 08 — Off-chain Indexing

**Course:** Ethereum 0–100, Edition 1

**Prerequisite:** [Tokens and Composition](../module07-tokens-and-composition/README.md). Use Python 3.12+ and setup's SQLite check; Lesson 8.1 supplies the networking/JSON bridge and 8.2 teaches the required SQL operations.

## Purpose

Build a standard-library pipeline from bounded RPC evidence through validated events to an atomic, replayable SQLite view. Learn to distinguish source evidence, interpretation and canonical-history recovery.

## Learning objectives

1. Validate source/schema and numeric order before projection.
2. Persist exact amounts and deduplicate both records and effects.
3. Commit journal, projection and checked progress together.
4. Recover a replaced suffix under verified deployment and refuse stale identity after reset.

## Chapters

| Lesson | Textbook | Independent exercise |
|---|---|---|
| 8.1 | [Reading and decoding logs](lesson01-reading-and-decoding-logs.md) | [Exercise](exercises/lesson01/lesson01.md) |
| 8.2 | [Persistence and replay](lesson02-persistence-and-replay.md) | [Exercise](exercises/lesson02/lesson02.md) |
| 8.3 | [Reorg recovery](lesson03-reorg-recovery.md) | [Exercise](exercises/lesson03/lesson03.md) |

## Study and evidence workflow

Read the conceptual explanation and worked example before predicting and completing the independent task. Keep source observations, expected results and conclusions separate. Each exercise names prerequisites and artifacts; there is no arbitrary time or answer-length cap. Do not copy teaching output as evidence from your run.

Complete the [100-point assessment](assessment.md) after all three exercises. Keep learner code/answers beside their specification in a private project; only course specifications are public. The coverage and actual checks are recorded in the [Modules 08–10 validation report](../docs/coverage-modules08-10.md).

## Lab Escrow checkpoint

Build a replayable SQLite index bound to deployment and canonical block evidence.

**Previous:** [Tokens and Composition](../module07-tokens-and-composition/README.md)

**Next:** [Networks and Operations](../module09-networks-and-operations/README.md)

**Status:** Not started
