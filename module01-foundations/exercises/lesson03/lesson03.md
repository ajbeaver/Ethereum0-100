# Exercise 1.3 — Audit linked history and a local reset

**Textbook:** [Blocks and finality](../../lesson03-blocks-and-finality.md)\
**Prerequisites:** Lessons 1.1–1.2 and all of Lesson 1.3. Use distinct fresh local runs: default automining for Part B, manual mining for Part C. Do not use state-loading options or unrelated transactions. Public endpoints are used only for read-only Part D; never submit a public transaction.

## A — Predict

A receipt identifies transaction T in height 7 with block hash X. A later query at height 7 gives hash Y. Explain what has changed about the evidence, give two possible causes to investigate, and explain whether T could later appear in another block. Do not assume this observation alone proves a mainnet reorg.

Prerequisites: §1.3.1–3.

## B — Build and audit your own history record

Create `history.md`. Send two transfers from Alice to Bob, first 0.004 ETH and then 0.006 ETH, waiting for each receipt before the next send. Use the methods taught in 1.2 and §1.3.3–4 rather than copying the worked example's observations.

For run A retain endpoint, chain ID, versions and starting state; both transaction hashes/receipts; inclusion heights and hashes; corresponding block records and their parent hashes. Verify each receipt hash agrees with its block, each block lists the expected transaction, and the second block's parent is the first block's hash. Also compare the first block's parent with height 0 on this fresh run. Explain what those checks establish and leave unknown.

Restart only this local node as in §1.3.6. Before any new sends, label observations run B and successfully query chain ID and height. Look up both old receipts with raw RPC and at least one with the non-polling human receipt command. Record actual results/errors separately from run A. Explain missing-result versus connection-error versus included-failure interpretations, and why familiar accounts/chain ID are not sufficient to reuse the old history record.

If the transfer blocks were not consecutive, retain the unexpected evidence, identify the cause or restart a correctly isolated run, and explain the correction. Do not assert links you did not inspect.

Prerequisites: §1.3.3–4 for capture/parent verification, §1.3.6–7 for reset, lookup and troubleshooting. The reset is a lab experiment, not a mainnet finality test.

## C — Pending state, explicit blocks and ordering

Use a fresh manual-mining node as taught in §1.3.9. Choose a fourth prefunded account as recipient so this investigation differs from the demonstration. Submit three transfers: Alice nonce 0 with tip 2 gwei, Alice nonce 1 with tip 5 gwei, and Bob nonce 0 with tip 4 gwei, in that order. Use a sufficient shared cap and three distinct small wei amounts of your choice. Before submission predict the FIFO and fee-policy order and distinguish the constraint you expect to hold under both.

Record starting height/nonces, node version/options, hashes, pool status/content, one pending transaction and a missing receipt before explicit mining. Produce one block; inspect header fields, ordered transactions, transaction indexes, receipts, individual and cumulative gas. Verify receipt/block identity and the relation between individual and cumulative gas. Repeat from a fresh node with the other ordering policy, holding submissions and all transaction terms constant. Explain why the observed order is a tested local policy, not a universal production rule. Plain transfers to one recipient may commute even when their order differs; explain why that need not hold for competing contract actions.

On a third fresh manual run isolate an Alice nonce gap: submit only nonce 1, inspect, mine, then submit nonce 0 and mine again. Preserve observations before/after filling the gap; explain eligibility rather than merely showing eventual success. No contract, relay, validator or front-running bot is requested.

Prerequisites: §1.3.8–9 and 1.2 fee/nonce interpretation. Save manual experiments in a separate section of `history.md`; do not mix them with automining run A or reset run B.

## D — Read a real block without a wallet

Apply §1.3.10's read-only method to another block: start with beacon slot **4700014**, obtain its execution number/hash from the payload, then query that execution block by its hash using `eth_getBlockByHash` with final parameter `false` (the same block-result schema as the demonstrated number query). Retain source URLs/methods, retrieval date, slot, proposer index, execution number/hash, beacon root/canonical flag, ordered first three transaction hashes, transaction count, gas usage/limit, base fee and any provided finalized/optimistic flags. Interpret the fee recipient separately from proposer identity. No individual historical receipt is guaranteed; if queried, retain missing data honestly.

If that slot is unavailable, record the access failure and use the committed worked observation as recorded-source analysis. Do not invent an independent current query. Compare the public evidence with your local experiment: which fields are common, which need a consensus API, and which builder/finality claims remain unproved? Explain one concrete provider trust or retention limitation. This requires data interpretation, not building a consensus verifier.

Prerequisites: §1.3.10 teaches both interface schemas and the source-failure policy; the exercise explicitly assigns the additional block-by-hash lookup to the [execution API block specification](https://ethereum.org/developers/docs/apis/json-rpc/#eth_getblockbyhash). Read only method parameters/return fields. JSON decoding and numerical interpretation are demonstrated in the lesson.

## E — Specify an evidence policy

A UI wants to call a recent escrow release “final” immediately after a successful receipt. Propose distinct submission, execution and settlement labels. Explain the additional chain-view/consensus evidence a mainnet policy would require, why descendant depth is not the same mechanism as finality, and which claims this Anvil experiment cannot establish. You need not implement consensus or a production ancestry verifier.

Prerequisites: §1.3.2 and §1.3.5. Keep the scenario single-chain; bridge policy belongs later.

## Submission and completion criteria

Save `history.md` and `lesson03-answers.md` beside the specification. Put predictions and Part E reasoning in the answer file. Keep run A and run B in separate tables with raw evidence and explanations of any discrepancies.

- [ ] Every inclusion and parent claim is supported by full hashes and block context.
- [ ] Missing receipts are captured before new activity after restart.
- [ ] Reset observations are not presented as consensus reorganization or finality evidence.
- [ ] Labels correspond to evidence, with endpoint trust and simulator limits stated.
- [ ] Both manual ordering policies and the nonce-gap observations are reproducible.
- [ ] The real-block investigation separates execution/consensus fields and fresh/recorded evidence.

Only the bounded RPC reference in Part D is additional research. No source implementation is required. Use installed command help for syntax differences.

**Status:** Not submitted
