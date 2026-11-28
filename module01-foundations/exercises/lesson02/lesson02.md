# Exercise 1.2 — Reconcile a transfer and reason about retries

**Textbook:** [Transactions and gas](../../lesson02-transactions-and-gas.md)\
**Prerequisites:** Lesson 1.1, setup, and all Lesson 1.2 knowledge checks. Use a fresh, quiet loopback Anvil with distinct plain Alice/Bob accounts; neither should be the block fee recipient. Keep the RPC URL explicit. No contract implementation or public transaction is required.

## A — Predict before sending

A successful plain transfer sends 3,000 wei, uses 21,000 gas and pays an effective price of 2 gwei per gas. Predict both signed balance deltas. Then consider an included failed contract call attempting the same value with the same stated gas/price. Predict both deltas and nonce behavior. Explain why an actual contract call need not use the same gas as a plain transfer; the equality here is a supplied hypothetical assumption.

Prerequisites: §1.2.2–3 and §1.2.5. Save predictions before executing Part B.

## B — Gather independent transfer evidence

Create `transfer.md` for a transfer of 0.002 ETH from Alice to Bob. Choose explicit fee caps suitable for the default node using the method in §1.2.4; do not assume the worked example's effective price. Record chain ID, endpoint, tool versions, initial state, one fixed before height/hash, both balances and sender nonce. Submit once, retain the hash, then collect the transaction, receipt and fixed after height/hash, balances and nonce.

Identify sender, destination, value, input, type and nonce in the transaction. Identify status, gas used, effective gas price and block identity in the receipt. Calculate the actual fee and verify both signed balance-delta equations in integer wei. Show your arithmetic and compare predicted mechanisms with observed behavior. Explain why increasing the value alone would not double gas for this plain transfer.

Preserve exact commands/output as well as your summary. If the assumptions fail, explain and repeat under the stated starting state; do not silently discard contradictory evidence. Prerequisites: §1.2.1–4 and §1.2.7. No Python implementation is requested; integer calculations may use the demonstrated arithmetic method or an integer-capable calculator.

## C — Make a safe evidence decision

A deposit request with sender nonce 7 times out. Later, the provider reports no receipt and a latest sender nonce of 8. Someone proposes repeating the deposit with nonce 8. Explain what is known, what remains unknown, which read-only evidence you would seek, and how a distinct second deposit could occur. Contrast rebroadcasting identical signed bytes, replacing at nonce 7 and sending at nonce 8. Do not actually submit replacements or deploy a deposit contract.

Prerequisites: §1.2.5–6. The scenario does not supply enough evidence to declare the first deposit succeeded or failed; your reasoning should preserve that uncertainty.

## Submission and completion criteria

Save `transfer.md` and `lesson02-answers.md` beside this specification. Keep Part A predictions and Part C reasoning in the answer file; `transfer.md` contains Part B evidence/calculation. Include the read-only inspection procedure for missing evidence, but do not claim an unperformed lookup was observed.

- [ ] Actual transaction/receipt evidence matches my requested transfer and selected blocks.
- [ ] Integer balances reconcile with the receipt price under explicit assumptions.
- [ ] I distinguish included failure, rejection and unavailable evidence.
- [ ] My retry reasoning separates transaction identity from business intent.

If a command fails, retain the error and use §1.2.7 to investigate. No outside research is required beyond installed help for syntax differences.

**Status:** Not submitted
