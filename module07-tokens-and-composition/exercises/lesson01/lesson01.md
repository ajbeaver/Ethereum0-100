# Exercise 7.1 — ERC-20 balances and allowances

**Textbook:** [ERC-20 balances and allowances](../../lesson01-erc-20-balances-and-allowances.md)

## A — Predict

For a finite-allowance ledger with enough owner balance, Alice approves Bob for 40, Bob sends 15 to Carol, then tries to send 30. Predict balances/authority and which rejected operation must leave state unchanged.

## B — Implement an independent teaching fixture

Create a fresh Forge project and `test/AllowanceLedger.t.sol` containing or importing your own minimal finite-allowance ledger. Implement balance query, owner approval replacement and delegated transfer. You may initialize supply to a specified test owner through a constructor; no public mint policy is required. Prove spender and recipient can differ, excessive spending preserves balances/allowance, and two spenders have independent authority. Extract one requirement from ERC-20 Methods → approve/transferFrom or its return-value note and link it to a test.

Document omitted standard features and do not label the fixture production-compliant. The textbook's library-based DemoCoin is a reference observation, not a source implementation for this task. Record exact tool/test-library versions and all test commands/results.

## C — Explain the trust boundary

What can go wrong if a caller grants credit after a token reports false? Explain what SafeERC20 can normalize and which accounting/authority assumptions remain.

Prerequisites: 7.1 §1–2 teaches units/roles, §3 setup/testing, §4 return semantics, §5 fixture mechanisms/spec reading. The bounded primary reading is ERC-20 Methods → approve/transferFrom and the return-value note, not the whole token ecosystem. Keep predictions, source notes/results and reasoning in `lesson01-answers.md`.

Completion requires retained predictions, reproducible evidence, justified conclusions and an explanation of discrepancies. No completed student solution is supplied.

**Status:** Not submitted
