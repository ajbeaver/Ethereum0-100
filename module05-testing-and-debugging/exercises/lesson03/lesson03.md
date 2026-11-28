# Exercise 5.3 — Fuzzing and invariants

**Textbook:** [Fuzzing and invariants](../../lesson03-fuzzing-and-invariants.md)

## A — Predict

A test checks only the vault's final balance after a user withdraws. Can it detect that another user's credit was changed? Name a per-user property and the model state needed to test it.

## B — Implement a meaningful property

Use a separate copy of your own LocalCredits project with the API in Exercise 5.2. In `test/LocalCreditsFuzz.t.sol`, generate two bounded positive deposits by distinct actors, withdraw one actor's entire credit, and assert that actor's zero credit, the other's unchanged credit and enough vault assets to cover remaining obligations. State a justified finite bound, fund test actors, and include deterministic tests at both boundaries. Record fuzz runs and the chosen seed if reported.

Add a small handler-based invariant campaign for the same supported deposit/withdraw operations. Maintain independent expected credits for both users, check them and solvency after each action, restrict the targeted selectors and record successful/reverted action counts. Include at least one deterministic successful action for each user so a campaign doing no useful work is visible. Do not copy the StepCounter's model as if it accounted for ETH.

## C — Challenge your testing claim

How could these tests pass without ever completing a successful withdrawal? Explain which targeting, bounds, model and coverage checks would reveal that defect. State the limits of your run/depth/input domain.

Prerequisites: 5.3 §1–3 teaches fuzzing, bounds, handlers, targets and ghost models; §4 transfers the method to two-user credits; §5 teaches diagnosis and limits. Save predictions/reasoning/output in `lesson03-answers.md`. Keep source/tests in the separate exercise project, not the original coursework.

Completion requires retained predictions, reproducible evidence, justified conclusions and an explanation of discrepancies. No completed student solution is supplied.

**Status:** Not submitted
