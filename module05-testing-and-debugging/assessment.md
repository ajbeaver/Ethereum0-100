# Module 05 — Final assessment

**Scope:** Lessons 5.1–5.3 and their exercises. **Total:** 100 points.

Use a new disposable local project for each independent assignment, preserving earlier coursework. Complete the lessons/exercises first. Keep predictions, reasoning, source/tool revisions and commands/results in `assessment-answers.md`; store source/tests in the named assignment folders. No public transactions, live exploits or upstream posts are required. There is no arbitrary answer-length limit.

## A — Explain the mechanisms (30 points)

Answer ten questions. Each earns 1 point for a correct distinction and 2 for a justified mechanism/evidence limit; a bare term earns at most 1. These are new explanations, not a request to paste the textbook.

1. When does setUp run, and why must tests not depend on each other? Prerequisite: 5.1 §1–3.
2. What can consume a one-call prank before the intended update? Prerequisite: 5.1 §3–4.
3. Which checks distinguish precise rejection from an unrelated revert? Prerequisite: 5.1 §4.
4. How do you produce a focused call trace, and what does it establish? Prerequisite: 5.2 §1–3.
5. How do custom errors, Error(string), Panic(uint256) and empty bytes differ? Prerequisite: 5.2 §1.
6. Why does a selector alone not establish the frame or trusted source of an error? Prerequisite: 5.2 §1–2.
7. What does a fuzz counterexample provide, and how should it be retained? Prerequisite: 5.3 §1/5.
8. How does a stateful invariant campaign differ from a one-input test? Prerequisite: 5.3 §1–3.
9. Why must a handler model be independent and its targets explicit? Prerequisite: 5.3 §3–5.
10. Why is balance >= liabilities more appropriate than equality when unsolicited ETH is possible? Prerequisite: 5.3 §4.

## B — Independent practice (50 points)

### B1 — Unit tests (10 points)

In `assignment01/`, independently create a credit registry with one immutable operator, two named recipients and an operator-only `addCredit(recipient,amount)` method. Include explicit error data for unauthorized calls. Test a successful credit, exact unauthorized rejection with unchanged state, independent recipient records and isolated starting state. State any intentionally unsupported behavior. Prerequisites: 5.1 §1–5, mappings/authorization in Module 03.

### B2 — Trace interpretation (15 points)

In `assignment02/`, use a separate copy of your TimedRecord exercise. Its API is open(payee,amount,deadline), release(id) before expiry, refund(id) at/after expiry, and lookup(id); the recorded payer alone may settle an Active record. Construction is taught in 4.3. Reproduce one wrong-caller and one wrong-time failure with separate focused tests, capturing exact errors and relevant before/after state. If your contract shares one error for both, first choose distinct documented custom errors, then verify their ABI encoding. Retain the shortest annotated call path establishing which guard ran. Prerequisites: 5.1 §3–4, 5.2 §1–5 and 4.3; no Module 06 material is required to complete it.

### B3 — Independent credit model (25 points)

In `assignment03/`, independently build a two-user credit vault supporting payable deposit and caller-owned partial withdrawal to a chosen recipient. Reject zero/over-limit withdrawals; propagate failed delivery. This extends Module 04's full-withdrawal requirements using the rule in 5.3 §4. Write model-based fuzz tests and a targeted handler invariant campaign over deposits/withdrawals. Check both users' expected credits and solvency after actions; include deterministic zero, full, over-limit and rejecting-recipient cases. Record bounds, run/depth/selector configuration and action/revert counts. Prerequisites: 5.3 §1–5 and 5.2 failure recovery.

## C — Applied design reasoning (20 points)

1. Why can a broad expected-revert assertion hide an authorization regression? Apply your explanation to a fixture with both invalid caller and invalid time.
2. Which evidence would tell you whether a failed withdrawal reached its recipient, and why must a later valid withdrawal also be tested?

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
