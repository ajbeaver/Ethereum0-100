# Exercise 10.1 — Implement the contract from the specification

**Textbook:** [Implement the contract from the specification](../../lesson01-escrow-contract-specification.md)

## Prerequisites and project boundary

Complete Modules 03–09 and Lesson 10.1 checkpoints A–D. Create a new capstone Foundry project; do not overwrite earlier coursework. Pin the taught compiler/target/test dependency and keep local-only accounts. No complete contract implementation is provided.

## A — Predict independently

Alice opens 9 wei for Bob, releases before the deadline, and Bob attempts withdrawal to a rejecting recipient. Trace record state, active principal, unpaid total, owner credit, vault balance and surviving events after each operation. Keep predictions before running tests.

## B — Implement in checkpoints

Write `src/LabEscrow.sol` from the exact method, state, precondition and event tables in Lesson 10.1. Publish getter ABI signatures, error semantics, authority matrix and callback policy in `design.md` before indexer integration. Preserve native-ETH scope, historical records, ID progression, no global admin/upgrade/history loop and no receive function.

Add tests for successful open/release/refund/withdrawal, exact deadline, invalid inputs, wrong caller, missing IDs, repeated settlement, zero credit/recipient, alternate recipient, failed payout rollback and nested withdrawal protection. Assert unchanged state on rejection, per-owner accounting and aggregate solvency. Decode event schemas/order and demonstrate no surviving log from a reverted path. Use an honest user's separate funds in the callback fixture.

## C — Explain the boundary

Which effects and event must be complete before recipient control? Which callback paths are permitted and why? How could an aggregate total pass while ownership is wrong? Save source/tests/config plus `lesson01-answers.md` with predictions, commands/output and reasoning. Prerequisites: §10.1.1 transition rules, §10.1.2 ledger, §10.1.3 call boundary, §10.1.4 events and §10.1.5 checkpoint/testing method, supported by Modules 04–06.

**Status:** Not submitted
