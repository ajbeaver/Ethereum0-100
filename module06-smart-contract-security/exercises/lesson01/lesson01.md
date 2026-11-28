# Exercise 6.1 — Reentrancy

**Textbook:** [Reentrancy](../../lesson01-reentrancy.md)

## A — Predict

An attacker's recorded credit is 1 ETH, and a vault holds 3 ETH including an honest user's funds. Predict assets and claims after one successful nested withdrawal if credit is cleared only after delivery. Distinguish nested execution from two concurrent transactions.

## B — Reproduce and repair independently

Create a fresh local Forge project with a deliberately vulnerable two-depositor credit vault and a one-callback receiver. Specify deposit/credit/withdraw operations yourself using the previously taught mechanisms. Demonstrate duplicate payment with enough honest funds to expose it. Then create a separate corrected version using effects before interaction and an explicit nested-withdrawal policy. Assert one legitimate payment, consistent liabilities and preservation of the honest user's claim. Verify a nonattacking contract recipient still receives funds and a rejecting recipient does not lose credit.

Keep versions isolated and label their intended behavior. Save tests under `test/`; include the focused trace identifying stale state and callback order. Do not submit or deploy the vulnerable fixture to a public network. The single-claim RefundDemo is an analogous textbook example, not your multi-user exercise implementation.

## C — Review the shared state

List other exposed functions you would inspect during the payment callback and explain what state must already be consistent. Why does a guard on one entry point not establish all those properties?

Prerequisites: 6.1 §1–2 teaches threat/attack mechanics and trace; §3–4 teaches repair, guards and callback-wide invariants; §5 and Module05 teach fixture troubleshooting/tests. Save predictions, commands, results and reasoning in `lesson01-answers.md`.

Completion requires retained predictions, reproducible evidence, justified conclusions and an explanation of discrepancies. No completed student solution is supplied.

**Status:** Not submitted
