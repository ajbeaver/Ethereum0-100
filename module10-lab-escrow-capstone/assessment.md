# Module 10 — Final Assessment

**Scope:** Lessons 10.1–10.3\
**Total:** 100 points

Complete all three lessons and exercises first. Keep predictions visible and save reasoning in `assessment-answers.md`; retain each practical artifact below. Use a fresh private project, explicitly labeled source/synthetic evidence and disposable local nodes. No arbitrary answer-length cap applies.

## Part A — Knowledge assessment (30 points)

Choose one answer per question. Each question is worth 3 points.

**1.** Who can release a deposit in this specification?

A. Any caller\
B. Payee\
C. Payer before the deadline\
D. Payer only after the deadline\

**2.** When can a refund first succeed?

A. At the deadline\
B. One second before the deadline\
C. Only after a withdrawal\
D. At open\

**3.** Who selects the withdrawal recipient?

A. The deployer\
B. The credit owner\
C. The block proposer\
D. The original payee of any deposit\

**4.** What information distinguishes logs from different histories at the same height?

A. Block hash\
B. Decimal precision\
C. Sender balance only\
D. Compiler path\

**5.** What should a duplicate withdrawal delivery do?

A. Subtract credit again\
B. Advance the deposit ID\
C. Leave projection unchanged\
D. Delete the database\

**6.** Which evidence lets you compare the projection and getters fairly?

A. Same checked block\
B. Only the latest state from every request\
C. Same contract filename\
D. Same wall-clock second\

**7.** What preserves a claim after a recipient rejects ETH?

A. Committing the credit deletion\
B. Ignoring the Boolean\
C. Reverting the withdrawal\
D. Retrying from a different owner\

**8.** What catches a wrong payee with correct total credit?

A. Aggregate balance alone\
B. Per-user credit assertions\
C. Compiler warnings alone\
D. A later block height\

**9.** What is expected after an unsolicited ETH transfer?

A. An automatic payer credit\
B. A new active deposit\
C. A higher surplus with unchanged liabilities\
D. A lower contract balance\

**10.** Which proves the demo is reproducible?

A. A screenshot with no commands\
B. A clean start with recorded commands and checked results\
C. An address from an older Anvil run\
D. A successful build alone\

## Part B — Independent practice (50 points)

### Assignment 1 — Contract acceptance (10 points)

Submit your independently written `src/LabEscrow.sol`, Foundry config/dependency revision and focused tests mapping every required transition/precondition to observable behavior. Cover exact deadline, repeated settlement, failed payout, callbacks and ownership/aggregate invariants. Include canonical event/getter signatures, indexed field order and callback policy. Prerequisites: Lesson 10.1 checkpoints A–D, Exercise 10.1 and Modules 03–07. No complete course implementation is supplied.

### Assignment 2 — Indexer acceptance (15 points)

Submit your indexer/tests and manifest generated from an actual local run. Demonstrate identical imports, empty range, conflicting duplicate rejection, lossless large amount, atomic failed batch/retry, retained-deployment suffix recovery and stale-creation refusal after reset. Compare a local projection with pinned getter results and a manually predicted expected state. Prerequisites: Lesson 10.2 checkpoints E–I, Exercise 10.2 and Modules 08–09.

### Assignment 3 — Clean-room evidence and handoff (25 points)

Submit the complete project and execute its clean-room instructions from a new local node/database. Include named tests for wrong callers, exact boundaries, failed payout, callback, ownership/solvency and duplicate/replaced evidence. In `demo.md` retain receipts, block identities and pinned reconciliation across both settlement paths, replay, suffix recovery and stale-manifest refusal. Add controlled unsolicited-assets evidence showing unchanged recognized liabilities. Map each requirement to a named test or exact demo section; publish assumptions and residual risks in `threat-model.md`. Prerequisites: Lesson 10.3 checkpoints J–M and Exercise 10.3. Do not deploy with real funds.

## Part C — Design reasoning (20 points)

Each answer is worth 10: 6 for a correct model and 4 for applying it to the capstone.

1. Explain how pull payments isolate a rejecting recipient from settlement and other users' withdrawals while preserving the rejected owner's claim. Include callback-visible accounting and event rollback. (§10.1.2–4, §10.3.3)
2. Why do journal, projection and checkpoint need one commit boundary, and why does that not itself prove canonicality or correct ownership? (§10.2.3–5, §10.3.4)

## Grading and review

Part A remains 30 points (10 questions ×3); practical assignments are 10/15/25 points; design reasoning is 20, total 100. For each practical assignment award 60% for required behavior, 30% for reproducible evidence and 10% for clear interpretation. For design answers use the 6-point model / 4-point application split above. Record the unmet criterion, not only a score.

**90–100:** mastered; **75–89:** passed with targeted review; **below 75:** repeat affected observations and revise. Correct category errors before proceeding: missing evidence is not failed execution, source data is not automatically canonical, passing tests are not a production audit, and local simulator behavior is not mainnet consensus evidence. Do not leak secrets or modify another learner's files.

**Status:** Not submitted
