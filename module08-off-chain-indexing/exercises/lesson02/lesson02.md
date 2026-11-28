# Exercise 8.2 — Commit a journal and replay a view

**Textbook:** [Commit a journal and replay a view](../../lesson02-persistence-and-replay.md)

## Prerequisites and starting state

Complete Lesson 8.1 and Exercise 8.1. Reuse your own validated ReadingSet packet/decoder; if missing, construct it using that specification before proceeding. Start with a new SQLite file in this exercise directory and Python 3.12+. Lesson 8.2's inventory demo is analogous teaching, not your import implementation.

## A — Predict crash boundaries

Predict the outcomes if events commit before progress, progress commits before events, or a unique journal still triggers projection effects for every delivery. Explain each using a repeated 7-unit credit example and identify the database transaction boundary needed.

## B — Build and test

Create `journal.py` with raw event identity/payload, numeric chain positions, a latest-reading projection and an end-height/hash checkpoint. Bind the database to the chosen synthetic deployment context. Import your packet twice: the second import must leave row count, projection and checkpoint unchanged. A conflicting payload with an existing identity must stop visibly.

Include one decoded value larger than `2**63 - 1`; store it losslessly as canonical decimal TEXT and verify exact Python-int round trip. Rebuild the projection from an empty derived view in numeric block/transaction/log order and compare with a manually predicted table.

Import a successful empty range with a known synthetic end-block hash. Inject an exception inside the database transaction after a journal write and before progress update. Catch it outside the transaction, reopen the database and show journal/projection/checkpoint all retain their prior committed state. Retry successfully and prove one application of effects.

## C — Explain and submit

Why can an empty range advance progress while a timeout cannot? Why is SQL SUM over amount strings unsuitable for uint256 accounting? Save code/tests/fixture and `lesson02-answers.md` containing predictions, actual results and the expected table. Prerequisites: §8.2.1–2 identity/SQL, §8.2.3 lossless values, §8.2.4 duplicate effects and §8.2.5–6 transaction/replay. No additional package is required.

**Status:** Not submitted
