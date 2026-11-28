# Exercise 2.2 — Calls and simulation

**Textbook:** [Calls and simulation](../../lesson02-calls-and-simulation.md)

## Readiness and starting state

Complete Lessons 2.1–2.2. Use a fresh quiet Anvil, distinct plain Alice/Bob accounts and explicit endpoint. No contract deployment, public funds or state overrides.

## A — Predict

Predict return data, balance, nonce and block effects of simulating seven wei from Alice to Bob. Contrast the evidence available after broadcasting that intent. Preserve the prediction before running it.

## B — Compare simulation with broadcast

Create `simulation.md`. Capture starting height/hash, both balances and sender nonce. Construct a seven-wei `eth_call` with explicit from/to/value/data and inspect the result. Verify unchanged committed state. Estimate gas and decode the returned quantity without treating it as a receipt. Broadcast once, retain its hash/receipt and compare fixed after-state balances/nonce. Reconcile Alice's fee and Bob's received value using actual receipt fields.

Explain empty byte success versus null receipt versus included status. Use your own values/outputs, not the textbook's two-wei observations.

## C — Evaluate a preflight claim

An escrow release simulation passes, but its transaction later fails despite identical destination/calldata/value. Explain two possible state/context differences and the evidence needed to investigate. Do not assert a cause the scenario does not establish.

## Submission and prerequisite check

Save predictions/design in `lesson02-answers.md`, evidence in `simulation.md`, beside this specification. §2.2.1–2 teaches execution/discard and comparison commands, §2.2.3 context, §2.2.4 estimation/errors and §2.2.5 policy; Module 01 teaches actual fee reconciliation. No undocumented recipient fixture or Solidity source is needed.

**Status:** Not submitted
