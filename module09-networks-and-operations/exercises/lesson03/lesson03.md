# Exercise 9.3 — Write and exercise an operational runbook

**Textbook:** [Write and exercise an operational runbook](../../lesson03-transaction-operations.md)

## Prerequisites and initial state

Complete Lessons 9.1–9.3. Use a new textbook Counter demo and manifest on a disposable local node. No capstone implementation is needed yet.

## A — Predict

A command times out after an open-deposit request. A later getter shows a new active deposit with the same amount/payer. Explain what additional transaction/application evidence identifies whether that request created it, and why the matching amount alone is insufficient.

## B — Runbook and evidence

Create `runbook.md` covering clean Counter deployment, manifest validation, fixed pre-state, simulation of increment, one broadcast, durable transaction-record capture, receipt/current-block verification and pinned getter reconciliation. Use the methods in §§9.3.1–2 and your own values/paths.

Simulate a missing CLI response honestly by retaining the hash separately then hiding that response from the operator procedure; reconcile through reads without resending. Add negative cases for a wrong contract address and stale manifest after restart. Show no broadcast occurs on guard failure. Repeating a receipt query should be safe; explain why repeating a send with a new nonce is different.

Add an alert/decision table for endpoint unavailable, receipt missing, included failure, changed checkpoint, growing index lag and unexpected application state. For each give evidence, impact and next read-only investigation. Where indexer/bridge behavior is not implemented in Counter, label that row a designed policy rather than a performed observation.

## C — Submit and justify

Save actual commands/output and `lesson03-answers.md` with original predictions and retry reasoning. Explain the difference between locally restoring an application view and changing chain state. Prerequisites: §9.3.1 stages, §9.3.2 Counter demonstration, §9.3.3 no-hash/retry policy, §9.3.4 monitoring and §9.3.5 handoff. Consult installed command help only for syntax differences.

**Status:** Not submitted
