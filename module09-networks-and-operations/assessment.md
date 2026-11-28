# Module 09 — Final Assessment

**Scope:** Lessons 9.1–9.3\
**Total:** 100 points

Complete all three lessons and exercises first. Keep predictions visible and save reasoning in `assessment-answers.md`; retain each practical artifact below. Use a fresh private project, explicitly labeled source/synthetic evidence and disposable local nodes. No arbitrary answer-length cap applies.

## Part A — Knowledge assessment (30 points)

Choose one answer per question. Each question is worth 3 points.

**1.** What helps protect ordinary signed transactions from replay across distinct chain IDs?

A. Contract name\
B. Chain ID in signed data\
C. RPC response ID\
D. Event signature\

**2.** What catches many stale deployments after an Anvil restart with the same chain ID?

A. Amount formatting\
B. Deploy receipt and canonical block check\
C. Wallet label\
D. Base fee cap alone\

**3.** What should be hashed for a manifest check against live code?

A. Actual runtime bytes at the recorded address\
B. The README title\
C. The ABI file alone\
D. The nonce as a string\

**4.** Which observation identifies a beacon proposer rather than merely an execution fee recipient?

A. Contract symbol
B. Consensus block proposer index
C. Execution base fee
D. SDK name

**5.** Which statement about external builders and relays is defensible?

A. Every valid transaction must use one relay
B. Relay availability/delivery is an additional infrastructure assumption
C. A relay makes invalid execution valid
D. A receipt proves the chosen relay

**6.** What may contribute to total L2 fees in addition to execution?

A. L1 data cost\
B. The sender’s token symbol\
C. The byte length of the wallet label\
D. The RPC request ID\

**7.** Which fact proves a transaction was included?

A. A successful ABI encode\
B. A receipt and its inclusion evidence\
C. A version banner\
D. A simulated return\

**8.** What can a retry with a new nonce do?

A. Create a distinct valid operation\
B. Always replace the old operation\
C. Always return the same hash\
D. Change only the JSON-RPC ID\

**9.** Which step should precede a write?

A. Guessing a contract address\
B. Verifying chain and target\
C. Deleting the deployment record\
D. Treating an absent receipt as success\

**10.** What can help reconcile a timeout without a returned hash?

A. Relevant on-chain state and sender nonce\
B. Token display name alone\
C. Bytecode size alone\
D. Shell prompt colors\

## Part B — Independent practice (50 points)

### Assignment 1 — Two deployments and identity guard (10 points)

Create `assignment01/` with manifests for two fresh textbook Counter instances and a read-only verifier. Record source/compiler/target/constructor settings and actual creation/runtime evidence. Test correct selection, swapped address, altered creation block hash and unavailable evidence; demonstrate no transaction on mismatch. Prerequisites: Lesson 9.1 and Exercise 9.1.

### Assignment 2 — Production and two-chain evidence (15 points)

Create `assignment02.md` with a synthetic source reorg, source reinclusion and destination completion. Key the status table by source/destination network and message ID, and state the evidence enabling every transition. Add a source note from Module 01's real mainnet case or official Beacon API schemas, distinguishing execution block/transaction/gas fields from slot/proposer/finality fields and unknown builder/relay provenance. If live access fails, label schema/captured-case evidence rather than inventing observations. Prerequisites: §9.2.1–5 and Exercise 9.2.

### Assignment 3 — Reproducible operation and monitoring (25 points)

In `assignment03/`, write/run a local Counter operational script or command transcript: deploy, validate manifest, simulate, broadcast one increment, save evidence, reconcile pinned state, repeat a read safely, and reject a stale manifest after full reset. Include a decision table for interrupted writes with/without a saved hash, and monitoring conditions for endpoint outage, unexpected application state and index lag. Label designed branches versus performed experiments. Prerequisites: Lesson 9.3 and Exercise 9.3; use only loopback Anvil.

## Part C — Design reasoning (20 points)

Each answer is worth 10: 6 for the correct model and 4 for scenario application.

1. Why does matching source/runtime code not uniquely identify deployment initialization, history or signing authority? Explain what the manifest guard establishes and leaves trusted. (§9.1.1–6)
2. How can familiar Solidity code require different monitoring/settlement policies on L1 and L2? Include transaction-pool/relay versus sequencer roles, fee components and destination completion. (§9.2.1–6, §9.3.4)

## Grading and review

Part A remains 30 points (10 questions ×3); practical assignments are 10/15/25 points; design reasoning is 20, total 100. For each practical assignment award 60% for required behavior, 30% for reproducible evidence and 10% for clear interpretation. For design answers use the 6-point model / 4-point application split above. Record the unmet criterion, not only a score.

**90–100:** mastered; **75–89:** passed with targeted review; **below 75:** repeat affected observations and revise. Correct category errors before proceeding: missing evidence is not failed execution, source data is not automatically canonical, passing tests are not a production audit, and local simulator behavior is not mainnet consensus evidence. Do not leak secrets or modify another learner's files.

**Status:** Not submitted
