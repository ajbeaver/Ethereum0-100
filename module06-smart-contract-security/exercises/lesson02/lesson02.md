# Exercise 6.2 — Authorization and griefing

**Textbook:** [Authorization and griefing](../../lesson02-authorization-and-griefing.md)

## A — Predict

Alice calls a relay that invokes a target. Identify `msg.sender` and `tx.origin` inside the target and explain the authority mistake an origin-based owner check can make.

## B — Exercise an authority matrix

Copy your own TimedRecord exercise from 4.3 into a separate test project. Its API is `open(address payee,uint256 amount,uint256 deadline) returns(uint256)`, payer-only `release(uint256)` before deadline and `refund(uint256)` at/after it, and `lookup(uint256)` returning payer/payee/amount/deadline/state. States are Missing, Active, Released, Refunded. If the original is missing, independently recreate those requirements from 4.3 rather than depending on an unspecified file.

Write the action/role/state/time matrix first. In `test/TimedRecordAuth.t.sol`, exercise payer, outsider and a typed relay. Prove Alice's call into the relay does not make it an authorized payer in TimedRecord. Test both terminal paths and the exact deadline boundary, with exact rejection reasons and preserved state. Arrange each rejection so unrelated invalid conditions do not mask the intended guard.

## C — Analyze liveness and ordering

Explain why a credit owner may choose a payout recipient without gaining authority over another owner's claim. Describe how one rejecting recipient could block a global push loop, and why per-user withdrawal isolates it. Finally analyze a hypothetical first-caller reward under opposite orderings of two valid actors: what can and cannot a sender nonce guarantee?

Prerequisites: 6.2 §1–2 teaches matrix/relay; §3 teaches delivery isolation; §4 teaches ordering; §5 and 5.1 teach boundary/actor controls. Save the matrix, observations and Parts A/C in `lesson02-answers.md`. No live attack or builder-market experiment is required.

Completion requires retained predictions, reproducible evidence, justified conclusions and an explanation of discrepancies. No completed student solution is supplied.

**Status:** Not submitted
