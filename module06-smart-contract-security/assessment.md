# Module 06 — Final assessment

**Scope:** Lessons 6.1–6.3 and their exercises. **Total:** 100 points.

Use a new disposable local project for each independent assignment, preserving earlier coursework. Complete the lessons/exercises first. Keep predictions, reasoning, source/tool revisions and commands/results in `assessment-answers.md`; store source/tests in the named assignment folders. No public transactions, live exploits or upstream posts are required. There is no arbitrary answer-length limit.

## A — Explain the mechanisms (30 points)

Answer ten questions. Each earns 1 point for a correct distinction and 2 for a justified mechanism/evidence limit; a bare term earns at most 1. These are new explanations, not a request to paste the textbook.

1. When does a reentrant callback execute relative to the original call? Prerequisite: 6.1 §1–2.
2. How does CEI change what a callback observes, and what does rollback restore? Prerequisite: 6.1 §3.
3. Why does an attack fixture need enough assets beyond the attacker's own claim? Prerequisite: 6.1 §2.
4. Why can tx.origin authorization mistake a relay interaction for authority? Prerequisite: 6.2 §2.
5. How can one reverting recipient block a global push-payment operation? Prerequisite: 6.2 §3.
6. How do caller-owned credits and recipient selection isolate failure? Prerequisite: 6.2 §3.
7. How do B, A and C change during open, settlement and successful withdrawal? Prerequisite: 6.3 §1–2.
8. Why can a correct aggregate hide wrong-owner or repeated-credit defects? Prerequisite: 6.3 §3.
9. How does unsolicited ETH affect solvency and recognized obligations? Prerequisite: 6.3 §1–2/4.
10. How do cross-user transaction ordering and nested callback execution differ? Prerequisite: 6.2 §4 and 6.1 §1.

## B — Independent practice (50 points)

### B1 — Cross-function callback review (10 points)

In `assignment01/`, independently extend a small two-user credit fixture with two public withdrawal wrappers sharing the same internal accounting. Specify their common nested-entry policy. Build a receiver attempting one callback through the other wrapper, and prove exactly one permitted payment and preserved honest-user credit. Include a normal contract-recipient success case. Prerequisites: 6.1 §2–5; Module 05 test/trace controls. Do not copy a full capstone implementation.

### B2 — Authority and failure isolation (15 points)

In `assignment02/`, arrange two owners with credits and one rejecting recipient. Prove failed delivery preserves the first owner's claim, the other owner can still withdraw, and neither can direct the other's credit. Retain an action/role matrix, exact rejection data and post-state assertions. Prerequisites: 6.2 §1–3/5 and 5.2 recovery tests.

### B3 — Independent accounting review (25 points)

In `assignment03/`, review a separate copy of your two-user ledger from Exercise 6.3, or recreate that exercise's explicitly stated small fixture if missing. Build an expected transition table for active deposits, release/refund credits, withdrawals, failure and an unsolicited balance increase. Test correct claimant, per-user values and aggregate solvency after every step. Include a separate faulty variant missing one accounting effect and show your test detects it; retain the failed mutant result and corrected result. Submit a bounded finding/report and remaining assumptions, kept local. Prerequisites: 6.3 §1–6 and 5.3 model/mutation methods.

## C — Applied design reasoning (20 points)

1. Why can happy-path solvency tests miss a callback theft? Explain the attacker preconditions and an independent observation that exposes loss.
2. How does a role-by-action/state matrix reveal an authorization hole? Include a liveness or ordering condition and describe a responsible reporting path.

Each design answer is worth 10 points: 6 for an accurate model and 4 for applying it to the scenario, with explicit assumptions.

## Grading and remediation

| Component | Points |
|---|---:|
| Knowledge |30|
| B1 |10|
| B2 |15|
| B3 |25|
| Design reasoning |20|
| Total |100|

For each practical assignment, retain the course's 60% requirements, 30% reproducible evidence, 10% clarity weighting. Requirements include the stated positive and negative cases and meaningful state assertions; evidence includes versions, starting state, actual commands/output and discrepancy interpretation. A claimed check without output does not earn evidence credit. Correctly diagnosing a failed run can earn reasoning credit but cannot replace the required successful behavior demonstration.

90–100: mastered. 75–89: passed with targeted revision. Below 75: revisit the named prerequisite and repeat the relevant task. Regardless of total, correct dangerous category errors such as treating any revert as authorization proof, zero useful fuzz actions as coverage, a library interface as honest accounting, or local tests as a production security audit. Do not submit real keys or publicly publish exploit details.

**Status:** Not submitted
