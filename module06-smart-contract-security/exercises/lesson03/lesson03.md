# Exercise 6.3 — Accounting and review

**Textbook:** [Accounting and review](../../lesson03-accounting-and-review.md)

## A — Predict

Starting at assets B=12, active principal A=8 and unpaid credit C=3, calculate the expected quantities after refunding an active 4, withdrawing 2 of credit, and failing a further payout. State any assumed available caller credit and explain the surplus.

## B — Construct a regression detector

Write `accounting-review.md` with a transition table for open, release, refund, withdraw, failed payout and unsolicited balance increase. Independently implement a small local ledger fixture with active deposit records, a terminal-state guard, per-user credits and aggregate totals. Use two users and unambiguous small amounts you choose. Create a deliberately faulty variant whose settlement adds credit without removing active principal, then show a justified assertion detects it. Correct it in a separate version and test correct recipient, per-user claims, totals, repeated settlement rejection and failed-payout preservation. Keep expected state independent from implementation getters.

No capstone implementation is supplied or required; the teaching fixture can have a deliberately smaller interface so long as its supported transitions/authority are explicit. Record focused tests/traces and what the mutant demonstrates.

## C — Prepare a review/disclosure note

Explain why checking only assets may miss a double-credit bug before withdrawal. State one remaining assumption your tests do not establish. Draft a local finding with preconditions, calls, expected/observed effects, impact and remediation; identify how you would locate a project's private security channel before reporting an exploitable real issue. Do not publicly post it.

Prerequisites: 6.3 §1–3 teaches accounting/model/mutation methods; §4 callback/event consistency; §5–6 review/reporting; Module05 supplies all test mechanics. Save predictions, commands/results and Part C in `lesson03-answers.md`, keeping the review table separate. No external research beyond an optional chosen project's security policy is required.

Completion requires retained predictions, reproducible evidence, justified conclusions and an explanation of discrepancies. No completed student solution is supplied.

**Status:** Not submitted
