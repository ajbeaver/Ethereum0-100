# Lesson 1.3 — Blocks, canonical history and finality

**Module:** [01 — Foundations](README.md)\
**Prerequisites:** Lessons [1.1](lesson01-state-and-accounts.md) and [1.2](lesson02-transactions-and-gas.md), including fixed-height reads, transaction/receipt fields and missing evidence. Keep setup's local Anvil workflow available. No distributed-consensus implementation is assumed.

## Learning objectives

Verify a receipt against its inclusion block, inspect parent links, distinguish inclusion/canonicality/depth/finality, and preserve before/after evidence across a local reset. Explain what a single endpoint and a simulator cannot establish.

## 1.3.1 — A chain links particular blocks, not just numbers

A block contains an ordered transaction list and refers to its parent through `parentHash`. Its **number**, also called height, locates a position. Its **hash** identifies a particular block header at that position. The **header** contains metadata and cryptographic references binding the block to its contents and resulting state. A child at height H+1 must refer to the appropriate parent hash at H in that chain view. Different blocks can occupy the same height in different candidate histories.

Execution begins from the parent's resulting state, then applies transactions in order. A receipt's `blockNumber` and `blockHash` locate the execution the endpoint reports. The transaction hash identifies the transaction itself; it does not commit to one permanent inclusion position. The same transaction can be included in a different block if history changes. [Blocks overview](https://ethereum.org/developers/docs/blocks/)

A **canonical chain** is the currently selected history. **Fork choice** is the rule/process for selecting a head among candidates. A **reorganization**, or reorg, replaces a previously selected chain suffix with another. **Suffix** means the later portion following a retained prefix. An **orphaned** block here means one no longer in the selected chain. A transaction from it may be re-included, remain pending, or disappear from the endpoint's current evidence.

Example: your notes say height 12, hash X, included transaction T. A later query says height 12, hash Y. The position is unchanged but the identity differs. This observation alone does not prove a mainnet reorg: a reset lab, switched endpoint, wrong chain, stale provider or faulty answer could also explain it. First investigate context. If this is a genuine changed canonical suffix, the receipt for T must be reconciled against the new chain; cached success is not enough.

## 1.3.2 — Consensus gives meaning to a selected history

The execution client checks transactions and computes state changes. The consensus client tracks proof-of-stake chain selection and finality. Validators propose and **attest**, meaning sign messages about the chain under consensus rules. A **slot** is a scheduled opportunity for a block; it can be empty. An **epoch** groups slots for coordination. A **checkpoint** is a designated chain reference used in consensus voting. [PoS overview](https://ethereum.org/developers/docs/consensus-mechanisms/pos/)

**Finality** is a stronger consensus property than merely being at the current head. It depends on sufficient stake-weighted votes and the protocol's fault assumptions; reverting finalized history entails serious consensus failure and punishable behavior under those assumptions. **Slashing** penalizes specified conflicting validator behavior. **Safety** concerns avoiding incompatible accepted outcomes; **liveness** concerns continuing to make progress. If enough validators cannot participate, finality can stall even while some new blocks appear. A UI must not manufacture finality from elapsed wall-clock time.

You do not need the voting algorithm or validator-key cryptography to evaluate this lesson's evidence. You do need to know that consensus finality is not the same mechanism as counting descendants. Anvil's usual immediate mining supplies convenient local execution blocks without running a real validator consensus network. Its tags and quick receipts do not demonstrate mainnet finality or measure the time a mainnet application should wait.

## 1.3.3 — Worked receipt-to-block verification

Use the same quiet node and known transfer from Lesson 1.2. If you restarted, create a fresh worked transfer using that lesson before continuing; do not pretend the old hash identifies a new run. Retain exact commands/results in notes.

```bash
cast chain-id --rpc-url "$RPC_URL"
cast receipt --rpc-url "$RPC_URL" --async "$TX"
INCLUDED=$(cast receipt --rpc-url "$RPC_URL" "$TX" blockNumber)
cast block --rpc-url "$RPC_URL" "$INCLUDED"
cast block --rpc-url "$RPC_URL" "$INCLUDED" --field hash
cast block --rpc-url "$RPC_URL" "$INCLUDED" --field parentHash
cast block --rpc-url "$RPC_URL" latest --field number
```

`INCLUDED` captures the receipt's inclusion height, not the current head. Read its full block record, then select the hash and parent hash for comparison. The full block's `transactions` list identifies transactions it contains; verify `TX` appears there. A human-readable transaction-hash list and a raw RPC list may format differently while representing the same identifiers.

On the fresh one-transfer example, expect inclusion height 1, your transaction hash in that block, a 32-byte hash matching the receipt, and a parent hash equal to the genesis block's hash. Check that last relationship explicitly:

```bash
PARENT=$((INCLUDED - 1))
cast block --rpc-url "$RPC_URL" "$PARENT" --field hash
```

`$((...))` is shell integer arithmetic. For a non-genesis inclusion block, subtracting one gives its expected parent height; it does not produce the parent hash. The block query retrieves that hash. Compare the complete hash strings, not just their first few characters. Never subtract from genesis and query height -1 as if it were a parent.

A matching receipt/block hash establishes agreement with this endpoint's current chain view. The link to the parent supports local consistency of the history you inspected. Neither establishes that an untrusted endpoint is honest, that every ancestor was independently verified by you, or that the block is finalized.

## 1.3.4 — Work through two linked transfer blocks

On a fresh quiet Anvil node, normal automining creates one block per submitted transaction. **Automining** means the local node mines immediately on receiving a transaction; it is a simulator convenience. Reads do not mine blocks. For this worked example use two small amounts distinct from the exercise:

```bash
FIRST=$(cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked \
  --async --value 0.0001ether "$BOB")
cast receipt --rpc-url "$RPC_URL" "$FIRST"
SECOND=$(cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked \
  --async --value 0.0002ether "$BOB")
cast receipt --rpc-url "$RPC_URL" "$SECOND"
H1=$(cast receipt --rpc-url "$RPC_URL" "$FIRST" blockNumber)
H2=$(cast receipt --rpc-url "$RPC_URL" "$SECOND" blockNumber)
cast block --rpc-url "$RPC_URL" "$H1"
cast block --rpc-url "$RPC_URL" "$H2"
cast block --rpc-url "$RPC_URL" "$H1" --field hash
cast block --rpc-url "$RPC_URL" "$H2" --field parentHash
```

Expect H1=1 and H2=2 on a fresh node, and the final two hash strings to match. First and second transaction hashes should differ; their values and sender nonces differ. Record each receipt's own block hash rather than assigning both the `latest` hash. If another sender or timer mined between these sends, the transfer blocks need not be adjacent: inspect intervening blocks or restart the specified quiet lab. Do not assert a direct parent relationship merely because you selected two transfers.

A useful evidence table has transaction hash, inclusion height, receipt block hash, queried block hash and queried parent hash. Add endpoint, chain ID and run context in accompanying notes. Construct rows from your outputs; a table containing placeholders is not observed evidence. Retain raw output so someone can check the summary.

## 1.3.5 — Inclusion, depth, safe and finalized

**Depth** counts later descendants. If a transaction is in block 5 and the head is 8 on the same chain, it has three descendants. Some interfaces call this four confirmations by counting the inclusion block too. State your convention. Depth changes as the head advances and can shrink or disappear after reorganization.

The RPC block tags `latest`, `safe` and `finalized` express different views where supported. `latest` selects the head; `safe` represents a stronger consensus-informed view than the head, but is not identical to finalized; `finalized` selects the endpoint's finalized reference. You can inspect them without submitting a transaction:

```bash
cast block --rpc-url "$RPC_URL" latest
cast block --rpc-url "$RPC_URL" safe
cast block --rpc-url "$RPC_URL" finalized
```

Anvil may map tags to simulator-specific values. A provider can also reject unsupported tags. Record actual behavior and scope; a returned tag label alone does not prove production consensus occurred. In a real application, showing that a finalized reference covers an inclusion requires establishing that the inclusion is an ancestor of that reference in the selected chain, not only comparing heights from unrelated or untrusted answers. [JSON-RPC block parameters](https://ethereum.org/developers/docs/apis/json-rpc/)

For a worked policy, imagine a local reservation UI with stages “submitted,” “included, execution succeeded,” and “ready under the configured settlement policy.” A hash permits the first label. A matching successful receipt/current inclusion block permits the second. The third needs additional policy evidence. On mainnet that policy might use finalized ancestry; on an L2 it also needs the specific settlement/bridge rules. A local Anvil demo can exercise label transitions but cannot certify the production policy.

Do not increase certainty simply because a transaction concerns a large amount, has waited a long time, or appeared in an explorer. Decide which evidence the action requires. Reversible UI updates and irreversible external fulfillment can reasonably have different policies.

## 1.3.6 — Reset experiment: preserve absence as evidence

Before resetting the worked two-transfer node, copy `FIRST`, `SECOND`, both receipts and their blocks into notes outside the node's memory. Shell variables in Terminal B usually remain when you restart only Terminal A, but they are not durable storage. Label this “run A.”

Stop only your local Anvil in Terminal A with Ctrl-C and restart the same command, without state-loading options. In Terminal B, label the new observations “run B” and query before sending anything:

```bash
cast chain-id --rpc-url "$RPC_URL"
cast block-number --rpc-url "$RPC_URL"
cast rpc --rpc-url "$RPC_URL" eth_getTransactionReceipt "$FIRST"
cast rpc --rpc-url "$RPC_URL" eth_getTransactionReceipt "$SECOND"
cast rpc --rpc-url "$RPC_URL" eth_getTransactionByHash "$FIRST"
cast receipt --rpc-url "$RPC_URL" --async "$FIRST"
```

On a fresh reset expect the familiar chain ID, height 0 and raw receipt results `null`. The transaction lookup also normally returns `null`. Cast's human receipt command may instead report not found with a nonzero exit status. These express missing evidence, not a mined status-0 receipt. `--async` prevents waiting indefinitely for an old receipt. A connection error is different again: the node may not yet be running. Verify chain ID/height successfully before interpreting absence.

Why query before another send? Anvil reuses deterministic accounts and initial nonces, and identical signed transactions can reproduce the same hash after reset. New activity can therefore obscure the intended missing-receipt demonstration. Also, identical-looking genesis metadata is not a universal unique run identifier. Retain the observed reset context; do not depend on a changed genesis hash as the sole reset detector.

Restart here replaces the whole local chain state; it is not a production consensus reorg. Earlier contract deployments would also disappear. Later reorg exercises use a snapshot after deployment to replace only a suffix while preserving its prefix. Recovery differs: replay may repair a changed suffix under a retained deployment; a missing deployment requires refusing stale identity or deploying again with a new record. You are not required to implement either recovery system in this lesson.

## 1.3.7 — Misconceptions, troubleshooting and checks

A receipt does not finalize itself because your terminal printed it. A height is not a unique block identity. A missing receipt is not proof that a transaction never existed. A mainnet reorg is not the only explanation for changed answers. Restarting a lab is not a way to reverse production funds.

If a block query returns missing after reset, retain the error and check the new height; do not replace the requested height with `latest` and call it the old evidence. If hashes mismatch, compare endpoint, chain, run, receipt height and full hash. If your transfer blocks are not consecutive, inspect the unexpected block and the node's mining configuration. If a tag is unsupported, record that limitation rather than inventing a finalized block. Consult `cast block --help` for syntax and the explicit tag references above for semantics.

Answer before the exercise:

1. If a receipt's block hash differs from the current hash at its height, which claim needs rechecking and what alternative explanations exist? (§1.3.1,3)
2. Why must you compare parent hashes rather than two adjacent numbers? (§1.3.3–4)
3. How do three descendants differ from finalized ancestry? (§1.3.2,5)
4. Why should old receipt lookups happen before any new sends after reset? (§1.3.6)

Complete the [independent exercise](exercises/lesson03/lesson03.md) and [module assessment](assessment.md). Next: [Module 02 — RPC and ABI](../module02-rpc-and-abi/README.md).
