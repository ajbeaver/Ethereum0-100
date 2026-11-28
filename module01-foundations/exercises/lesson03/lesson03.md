# Exercise 1.3 — Audit linked history and a local reset

**Textbook:** [Blocks and finality](../../lesson03-blocks-and-finality.md)\
**Prerequisites:** Lessons 1.1–1.2 and §1.3.1–7. Use a fresh quiet Anvil with default automining. Do not use public endpoints, state-loading options or unrelated transactions.

## A — Predict

A receipt identifies transaction T in height 7 with block hash X. A later query at height 7 gives hash Y. Explain what has changed about the evidence, give two possible causes to investigate, and explain whether T could later appear in another block. Do not assume this observation alone proves a mainnet reorg.

Prerequisites: §1.3.1–3.

## B — Build and audit your own history record

Create `history.md`. Send two transfers from Alice to Bob, first 0.004 ETH and then 0.006 ETH, waiting for each receipt before the next send. Use the methods taught in 1.2 and §1.3.3–4 rather than copying the worked example's observations.

For run A retain endpoint, chain ID, versions and starting state; both transaction hashes/receipts; inclusion heights and hashes; corresponding block records and their parent hashes. Verify each receipt hash agrees with its block, each block lists the expected transaction, and the second block's parent is the first block's hash. Also compare the first block's parent with height 0 on this fresh run. Explain what those checks establish and leave unknown.

Restart only this local node as in §1.3.6. Before any new sends, label observations run B and successfully query chain ID and height. Look up both old receipts with raw RPC and at least one with the non-polling human receipt command. Record actual results/errors separately from run A. Explain missing-result versus connection-error versus included-failure interpretations, and why familiar accounts/chain ID are not sufficient to reuse the old history record.

If the transfer blocks were not consecutive, retain the unexpected evidence, identify the cause or restart a correctly isolated run, and explain the correction. Do not assert links you did not inspect.

Prerequisites: §1.3.3–4 for capture/parent verification, §1.3.6–7 for reset, lookup and troubleshooting. The reset is a lab experiment, not a mainnet finality test.

## C — Specify an evidence policy

A UI wants to call a recent escrow release “final” immediately after a successful receipt. Propose distinct submission, execution and settlement labels. Explain the additional chain-view/consensus evidence a mainnet policy would require, why descendant depth is not the same mechanism as finality, and which claims this Anvil experiment cannot establish. You need not implement consensus or a production ancestry verifier.

Prerequisites: §1.3.2 and §1.3.5. Keep the scenario single-chain; bridge policy belongs later.

## Submission and completion criteria

Save `history.md` and `lesson03-answers.md` beside the specification. Put predictions and Part C reasoning in the answer file. Keep run A and run B in separate tables with raw evidence and explanations of any discrepancies.

- [ ] Every inclusion and parent claim is supported by full hashes and block context.
- [ ] Missing receipts are captured before new activity after restart.
- [ ] Reset observations are not presented as consensus reorganization or finality evidence.
- [ ] Labels correspond to evidence, with endpoint trust and simulator limits stated.

No additional research or source implementation is required. Use installed command help only for syntax differences.

**Status:** Not submitted
