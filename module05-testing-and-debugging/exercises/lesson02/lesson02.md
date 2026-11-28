# Exercise 5.2 — Traces and revert data

**Textbook:** [Traces and revert data](../../lesson02-traces-and-revert-data.md)

## A — Predict

A recipient reverts and its caller replaces the returned failure with `PayoutFailed()`. Predict which error the outer caller observes and which trace frame identifies the earlier failure.

## B — Build an integration test

In a new project, copy your own LocalCredits exercise from 4.2, preserving the original. Its API is `deposit() payable`, `withdraw(address payable recipient)` and `credit(address)`. Add a rejecting recipient fixture and a test that funds one owner's credit, fails a withdrawal to that receiver, then succeeds to a different willing recipient. Assert owner credit, vault assets and recipient gain after each operation. Use a precise expected outer error; if your chosen implementation uses a different documented error, encode that signature rather than inventing an observation.

Save tests in `test/LocalCreditsTrace.t.sol` and an annotated relevant call tree in `trace.md`; retain the complete focused `forge test --match-test ... -vvvv` output separately. If LocalCredits is missing, recreate its stated interface from 4.2's requirements before testing. Its withdrawal consumes only the caller's entire credit, uses effects before interaction and propagates delivery failure.

## C — Reason about failure isolation

What evidence distinguishes a rejection before reaching the recipient from a recipient failure translated by the vault? Why is a successful later withdrawal necessary evidence beyond a single expected revert?

Prerequisites: 5.2 §1–3 teaches frames/selection/error translation; §4 teaches failed-to-successful recovery; §5 and 5.1 supply diagnostics and fixture tools. Save Part A/C and source/version context in `lesson02-answers.md`. No public transaction is required.

Completion requires retained predictions, reproducible evidence, justified conclusions and an explanation of discrepancies. No completed student solution is supplied.

**Status:** Not submitted
