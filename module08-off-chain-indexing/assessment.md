# Module 08 — Final Assessment

**Scope:** Lessons 8.1–8.3\
**Total:** 100 points

Complete all three lessons and exercises first. Keep predictions visible and save reasoning in `assessment-answers.md`; retain each practical artifact below. Use a fresh private project, explicitly labeled source/synthetic evidence and disposable local nodes. No arbitrary answer-length cap applies.

## Part A — Knowledge assessment (30 points)

Choose one answer per question. Each question is worth 3 points.

**1.** Which two criteria identify the intended event stream?

A. Sender and gas price\
B. Contract address and event signature topic\
C. Chain height and receipt status alone\
D. Symbol and ABI filename\

**2.** How should `0x2` and `0x10` be ordered as positions?

A. `0x2` first\
B. `0x10` first\
C. They tie\
D. They cannot be compared\

**3.** Why chunk historical queries?

A. To force mining\
B. To limit response size and enable retry\
C. To change topics\
D. To skip block verification\

**4.** What prevents the same log identity from creating duplicate rows?

A. HTTP status\
B. Unique constraint\
C. A different ABI\
D. String sorting\

**5.** Which type can preserve decimal uint256 values without a 64-bit overflow?

A. SQLite INTEGER only\
B. Float\
C. Canonical decimal TEXT\
D. One-byte binary\

**6.** When should a checkpoint commit?

A. In the same transaction as its journal changes\
B. Before network fetch\
C. Before log inserts\
D. Only when a log exists\

**7.** What should the indexer compare at a checkpoint?

A. Block hashes\
B. Display labels\
C. Pending pool lengths\
D. Gas limits alone\

**8.** What must happen to a projection built from orphaned logs?

A. It must be kept as current\
B. It must be reconciled or rebuilt\
C. It must change contract addresses automatically\
D. It must increment the nonce\

**9.** How should a missing deployment after reset be handled?

A. Keep indexing the old address silently\
B. Assume all state equals zero\
C. Require a valid deployment record\
D. Treat all old events as final\

**10.** Which condition justifies processing an empty range as complete?

A. The RPC query and block evidence succeeded\
B. A timeout occurred\
C. The chain ID matched once\
D. A new deployment file was found without checks\

## Part B — Independent practice (50 points)

### Assignment 1 — Event evidence (10 points)

Write `assignment01.py` and a provenance-labeled saved JSON packet with two emitters and scrambled numeric chain positions. Use the ReadingSet schema from Exercise 8.1, new IDs/values and one unrelated signature. Filter/decode only the intended stream, test malformed data/address padding and show deterministic output order. Retain the raw packet and a manually expected table. Prerequisites: Lesson 8.1 and Exercise 8.1.

### Assignment 2 — Atomic import and lossless replay (15 points)

Build `assignment02.py` to import two explicit ranges, one empty, into a fresh SQLite file. Bind deployment context; store identity/raw payload and lossless values. Inject an exception before commit, reopen and prove journal/projection/checkpoint retain the old committed state. Retry, import duplicate evidence, reject a conflicting duplicate and rebuild the latest-reading projection. Include an amount above signed-64-bit range. Prerequisites: Lesson 8.2 and Exercise 8.2; no database package/server is required.

### Assignment 3 — Competing history (25 points)

Create `assignment03/` with a clearly labeled synthetic common prefix, two competing suffixes and a duplicate delivery, using your own values. Verify checkpoint mismatch, preserve valid creation identity, rebuild from only the selected canonical branch, and compare journal/projection/checkpoint with a manual expected table. Then perform the taught live SignalFeed snapshot replacement in a separate fresh local run and capture old/new block evidence; after full reset demonstrate stale-deployment refusal. Prerequisites: Lesson 8.3 and Exercise 8.3. Synthetic fixture tests and actual local observations must remain labeled separately.

## Part C — Design reasoning (20 points)

Each answer is worth 10: 6 for a correct model and 4 for applying it to a concrete scenario.

1. Why separate RPC fetching, deterministic decoding and projection? Apply your answer to a timeout, malformed ABI word and impossible settlement. (§8.1.1–5, §8.2.6)
2. Why retain raw event evidence after building convenient current tables? Explain a decoder correction, a canonicality change and the limits of endpoint-derived evidence. (§8.1.5, §8.3.1–5)

## Grading and review

Part A remains 30 points (10 questions ×3); practical assignments are 10/15/25 points; design reasoning is 20, total 100. For each practical assignment award 60% for required behavior, 30% for reproducible evidence and 10% for clear interpretation. For design answers use the 6-point model / 4-point application split above. Record the unmet criterion, not only a score.

**90–100:** mastered; **75–89:** passed with targeted review; **below 75:** repeat affected observations and revise. Correct category errors before proceeding: missing evidence is not failed execution, source data is not automatically canonical, passing tests are not a production audit, and local simulator behavior is not mainnet consensus evidence. Do not leak secrets or modify another learner's files.

**Status:** Not submitted
