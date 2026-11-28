# Exercise 10.3 — Deliver reproducible evidence and an honest handoff

**Textbook:** [Deliver reproducible evidence and an honest handoff](../../lesson03-final-verification-and-handoff.md)

## Prerequisites and scope

Complete the contract and indexer checkpoints and Lesson 10.3. The result is a local learning system, not a production-audited financial deployment. Do not use real funds or credentials.

## A — Diagnose before changing code

Tests pass but replay assigns a different payee credit from a pinned getter. Name three plausible sources of disagreement and the smallest evidence that would distinguish them. Separate decoder, ordering/history, projector and getter-context hypotheses.

## B — Demonstrate and hand off

Choose your own different amounts/roles from the textbook table and predict the intermediate record/owner/aggregate/balance states. Create project `README.md`, `design.md`, `threat-model.md` and `demo.md`. Document clean setup/build/test/deploy/manifest commands, ABI/events, actors, assumptions, expected output and source/tool revisions.

Run the clean-room procedure once from fresh Anvil and a new database. Demonstrate both settlement paths, alternate/failed payout, malicious callback with an honest claim preserved, duplicate import/full replay and pinned reconciliation. Include bounded fuzz/invariant tests with documented meaningful action coverage. In a separate controlled case, show unsolicited balance does not create credit, recording whether Anvil balance adjustment or vm.deal was used.

Create and replace a suffix after a retained deployment snapshot; prove stale checkpoint detection and reconstruction of only canonical evidence. Separately restart fully and demonstrate stale manifest refusal without new chain writes. Map each capstone requirement to an exact test name or demo section. Preserve errors/corrections and label designed policies versus observed operations.

## C — State the limits

What report/files would let another learner reproduce the first failing transition without your shell state? Which claims would still require independent security review, production key custody and chain-specific finality evidence? Save `lesson03-answers.md` with predictions and reasoning. Prerequisites: §10.3.1 expectations, §10.3.2 clean-room, §10.3.3 security, §10.3.4 recovery, §10.3.5 handoff and §10.3.6 scope.

**Status:** Not submitted
