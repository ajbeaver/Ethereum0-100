# Exercise 5.1 — Unit tests

**Textbook:** [Unit tests](../../lesson01-unit-tests.md)

## A — Predict

Two isolated tests each update a freshly constructed reading once. Predict whether the second test sees the first test's write. Explain how an intervening getter could consume a one-call prank intended for a state-changing call.

## B — Implement and test independently

Work in a new project, importing a copy of your own GatedMeter exercise from 3.3 without modifying the original. Its constructor accepts an operator, `overwrite(uint256)` is operator-only, and `reading()` returns the stored reading. Install the pinned test library using 5.1's workflow. Create `test/GatedMeter.t.sol` with an authorized update, an unauthorized attempt by a distinct actor, exact custom-error data and assertions that the rejected attempt preserves the reading. Add an explicit fixture-independence test. Capture `forge test` and a focused run with the tool/dependency versions.

If the earlier submission is missing, implement this stated small interface yourself using 3.3's taught authorization/error mechanisms; no supplied solution is required. Choose a custom error carrying the rejected caller, and document its signature.

## C — Explain the evidence

Which checks distinguish rejection for the intended authorization reason from an unrelated later revert? Explain what your tests do not prove about all callers or inputs.

Prerequisites: 5.1 §1–3 supplies setup/fixture/actor methods; §4 supplies exact error and unchanged-state checks; §5 supplies troubleshooting. Save predictions, interpretation, commands and output in `lesson01-answers.md` beside this specification. Start source/tests from empty files; do not paste the LimitBox demonstration as the exercise implementation.

Completion requires retained predictions, reproducible evidence, justified conclusions and an explanation of discrepancies. No completed student solution is supplied.

**Status:** Not submitted
