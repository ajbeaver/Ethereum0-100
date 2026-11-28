# Lesson 1.3 — Blocks, canonical history and finality

**Module:** [01 — Foundations](README.md)\
**Prerequisites:** Lessons [1.1](lesson01-state-and-accounts.md) and [1.2](lesson02-transactions-and-gas.md), including fixed-height reads, transaction/receipt fields and missing evidence. Keep setup's local Anvil workflow available. No distributed-consensus implementation is assumed.

## Learning objectives

Trace block formation from transaction pools through execution payloads and consensus proposals. Inspect pending/manual mining and nonce-constrained ordering; verify receipt/block/parent evidence; distinguish inclusion/canonicality/depth/finality; preserve reset evidence; investigate a real mainnet block through separate execution and consensus interfaces. Explain what a single endpoint and a simulator cannot establish.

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

## 1.3.8 — Formation: from signed requests to a proposed block

The earlier receipt examples began after the node had already made an ordering decision. To understand inclusion, work backward through the steps that produced that record. A transaction is constructed and signed with a sender nonce, destination, value, input and fee terms. The submitting endpoint checks it under local admission rules. Its pool can retain ready transactions and queue requests that cannot yet execute, such as nonce 1 when nonce 0 is missing. Admission does not reserve a block position, and no node sees all public/private order flow.

A payload constructor selects transactions against a specific parent state and executes them in a proposed order. Each step sees effects left by earlier steps. Nonces constrain order **within a sender**, but do not define a global order between different senders. Block gas capacity limits how much can fit. The constructor cannot skip an invalid prerequisite and pretend a later transaction executed against the original state. Candidate execution produces a transaction list, gas accounting, receipt information and a resulting state commitment.

The **execution payload** is the consensus block's execution component. It contains execution block identifiers, transactions, fee-recipient and resource fields, and fork-dependent additional data. The consensus block also includes a slot, proposer information and consensus operations. Its beacon block root and execution block hash are different identifiers for different structures. A slot is a scheduled opportunity; a missed slot need not produce an execution block. Consequently slot number and execution block number are not interchangeable counters.

Under local payload building, a consensus client coordinates with an execution client through the Engine API to obtain/check a candidate. Under external proposer-builder infrastructure, specialized builders construct candidates and offer them through relays; the proposer still performs consensus proposal duties. A bid or relay report is not a substitute for execution validation. Receiving nodes verify the execution transition and consensus rules; fork choice selects a head among candidates, and consensus voting later supplies finality evidence. See [node architecture](https://ethereum.org/developers/docs/nodes-and-clients/node-architecture/) and [MEV-Boost infrastructure](https://docs.flashbots.net/flashbots-mev-boost/introduction).

Consider two requests to consume one remaining reservation. Both can be individually valid against the initial state, but only the first executed may succeed. The second may be included with status 0 and a fee. This is **transaction ordering dependence**, not necessarily a consensus defect. A builder can choose an advantageous valid order; a user's earlier submission to one endpoint is not a fairness guarantee. Module 06 examines front-running and economic preconditions. Anvil's local ordering controls expose the mechanism without reproducing real proposer selection, relay auctions or economic incentives.

## 1.3.9 — Guided manual-mining laboratory

### Starting state and controls

Use a fresh disposable node, separate from your earlier automining run. In Terminal A stop only your lab node and start:

```bash
anvil --host 127.0.0.1 --port 8545 --chain-id 31337 \
  --hardfork cancun --no-mining --order fifo
```

`--no-mining` disables automatic and interval mining. `--order fifo` selects this version's first-in-first-out candidate policy among executable requests; it does not waive nonce or balance rules. `--hardfork cancun` fixes the local EVM rules used for these experiments. It is a reproducibility choice, not a claim that present mainnet stops at Cancun. Checked on Foundry 1.10.1; compare `anvil --help` if your installed options differ. [Anvil CLI](https://getfoundry.sh/anvil/reference/)

In Terminal B use setup's `RPC_URL`, `ALICE`, `BOB`, and put the third prefunded account in `CAROL`. No one should send from Carol during this run. Query `cast block-number --rpc-url "$RPC_URL"` and expect 0. The three sends below use different values so you can identify them independently in the mined order:

```bash
A0=$(cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked --async \
  --nonce 0 --value 101 --gas-limit 21000 \
  --gas-price 10gwei --priority-gas-price 1gwei "$CAROL")
A1=$(cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked --async \
  --nonce 1 --value 202 --gas-limit 21000 \
  --gas-price 10gwei --priority-gas-price 4gwei "$CAROL")
B0=$(cast send --rpc-url "$RPC_URL" --from "$BOB" --unlocked --async \
  --nonce 0 --value 303 --gas-limit 21000 \
  --gas-price 10gwei --priority-gas-price 3gwei "$CAROL")
printf '%s\n%s\n%s\n' "$A0" "$A1" "$B0"
cast block-number --rpc-url "$RPC_URL"
cast rpc --rpc-url "$RPC_URL" txpool_status
cast rpc --rpc-url "$RPC_URL" txpool_content
cast tx --rpc-url "$RPC_URL" "$A0"
cast nonce --rpc-url "$RPC_URL" --block latest "$ALICE"
cast nonce --rpc-url "$RPC_URL" --block pending "$ALICE"
cast rpc --rpc-url "$RPC_URL" eth_getTransactionReceipt "$A0"
```

An integer `--value` without an ETH unit suffix is wei. `--nonce` explicitly selects each sender position; do not guess it on a used node. The stated priority caps differ, but all fee caps permit inclusion on the default fresh node. `--async` is essential here: waiting synchronously for a receipt before mining would appear to hang.

Expected before mining: height stays 0; `txpool_status` reports three pending and zero queued on the tested version (`0x3`, `0x0`); `txpool_content` shows sender/nonce-organized records; transaction block identifiers are absent/null; latest Alice nonce is 0 while the node's pending view advances to 2. The raw receipt result is `null`. These are admitted requests without inclusion, not three failed receipts. Pool RPC namespaces are node-specific rather than a universally available provider feature.

### Produce and inspect the block

```bash
cast rpc --rpc-url "$RPC_URL" evm_mine
cast block-number --rpc-url "$RPC_URL"
cast block --rpc-url "$RPC_URL" 1
cast rpc --rpc-url "$RPC_URL" eth_getBlockByNumber 0x1 true
cast receipt --rpc-url "$RPC_URL" "$A0"
cast receipt --rpc-url "$RPC_URL" "$A1"
cast receipt --rpc-url "$RPC_URL" "$B0"
cast rpc --rpc-url "$RPC_URL" txpool_status
```

`evm_mine` instructs the local node to produce a block; its return is not an inclusion proof, so inspect the block and receipts afterward. The raw block method's final `true` requests transaction objects rather than only hashes. The block header exposes number/hash/parent, gas limit, gas used and base fee. Each transaction's `transactionIndex` is its zero-based position. Each receipt names the block, status and gas used; `cumulativeGasUsed` includes execution gas charged through that position, rather than only that transaction.

On the fresh FIFO run, expect transaction order A0, A1, B0 at indexes 0, 1, 2. Each plain transfer uses 21,000 gas; the block uses 63,000; cumulative receipt totals are 21,000, 42,000 and 63,000 in execution order. The pool drains. Compare each receipt block hash to the queried block. Do not sum cumulative totals to compute block gas: that would count earlier transactions repeatedly. A block hash is run-specific; save actual evidence rather than a textbook placeholder.

### Compare a second candidate policy

Preserve the FIFO observations. Restart Terminal A fresh with exactly the same command except `--order fees`. Repeat the three submissions in the same order with the same values, nonces and fee terms, then explicitly mine and inspect again. On Foundry 1.10.1 the observed fee-policy order is B0, A0, A1. Bob's ready nonce-0 request has a larger priority cap than Alice's ready nonce 0. Alice's nonce 1 has the largest priority cap, but cannot execute before her nonce 0. After nonce 0 executes, nonce 1 becomes eligible.

These controlled runs compare a local policy, not an Ethereum-wide sorting law. Private bundles, state dependencies, builder objectives and different implementations can yield other valid outcomes in production. If your version produces another order, retain pool/fee/state evidence, verify the chosen `--order`, and explain which constraints still hold. Do not silently relabel your actual sequence to match this example.

### Isolate a nonce gap

Start a third fresh FIFO/manual node. Submit only Alice nonce 1 using the demonstrated form, then inspect pool status and explicitly mine. On the tested version it is queued (`pending=0`, `queued=1`), the block contains no transfers, and that request has no receipt. Now submit Alice nonce 0, mine again, and inspect both receipts: nonce 0 must precede nonce 1 even though it arrived later. An empty block is possible; mining is not a promise that every known request was executable.

If a send is rejected, inspect the error before continuing. A reused nonce, wrong sender, insufficient funds or unacceptable fee terms are different causes. Restarting changes all experiment state; recording the starting height and sender nonce prevents a “mystery” gap caused by your own previous run. Never enable these debug controls on a public service or expose the local RPC port.

## 1.3.10 — Guided read-only mainnet investigation

The local experiment showed execution ordering. It supplied no real proposer, validator attestations or finality. Now inspect **execution block 15,537,394**, associated with **beacon slot 4,700,013** at the Merge transition. This historical specimen is small enough to study and illustrates how the two numbering systems differ. It is not a template for every field added by later forks.

No wallet or paid account is needed. The public provider used below can change retention/rate policy; the course includes a dated [observation subset](reference/mainnet-block-15537394.json) for offline study. Save outputs in a separate local investigation folder. These commands only read data:

```bash
OBSERVATION_DIR=$(mktemp -d)
printf '%s\n' "$OBSERVATION_DIR"
cd "$OBSERVATION_DIR"
curl --fail --silent --show-error \
  https://ethereum-beacon-api.publicnode.com/eth/v2/beacon/blocks/4700013 \
  > beacon-block.json
curl --fail --silent --show-error \
  https://ethereum-beacon-api.publicnode.com/eth/v1/beacon/headers/4700013 \
  > beacon-header.json
cast rpc --rpc-url https://ethereum-rpc.publicnode.com \
  eth_getBlockByNumber 0xed14f2 false > execution-block.json
```

`mktemp -d` creates a new unique temporary directory on macOS/Linux/WSL; the command prints its path before entering it. Keep that path and copy evidence into your study folder before temporary-file cleanup. This avoids silently overwriting a previous investigation. `curl` retrieves the public HTTP response and `>` saves it to a file. A Beacon API response wraps its block message under `data`; execution JSON-RPC uses a different schema. Cast prints the JSON-RPC result object directly, not the whole envelope. Here `0xed14f2` is block 15,537,394 in hex, while the Beacon API route takes a decimal slot. This is why substituting the execution number into a slot route queries a different object.

The following short reader demonstrates locating the relevant fields. `json.load` parses a file into dictionaries/lists; `obj["key"]` selects a named dictionary field; `len` counts a list; `int(hex_text, 16)` interprets a hexadecimal quantity. These operations observe data; they do not validate signatures or consensus:

```bash
python3 - <<'PY'
import json
with open('beacon-block.json') as f:
    beacon = json.load(f)
with open('beacon-header.json') as f:
    header = json.load(f)
with open('execution-block.json') as f:
    execution = json.load(f)
message = beacon['data']['message']
payload = message['body']['execution_payload']
print('slot/proposer', message['slot'], message['proposer_index'])
print('execution number', int(execution['number'], 16))
print('matching execution hash', payload['block_hash'] == execution['hash'])
print('transactions', len(execution['transactions']))
print('gas used/limit', int(execution['gasUsed'], 16), int(execution['gasLimit'], 16))
print('base fee wei/gas', int(execution['baseFeePerGas'], 16))
print('canonical/finalized', header['data']['canonical'], beacon.get('finalized'))
print('optimistic', beacon.get('execution_optimistic'))
PY
```

The checked 2026-11-27 observation reported slot 4700013, proposer index 347963, execution number 15537394, matching execution hash `0x56a9bb0302da44b8c0b3df540781424684c3af04d0b7a38d72842b762076a664`, 80 transactions, 29,983,006 gas used of a 30,000,000 limit, and base fee 48,811,794,595 wei per gas. The header said canonical, the block response said finalized, and `execution_optimistic` was false. A proposer **index** identifies a validator in the consensus registry; it does not reveal a human operator or prove which external builder/relay was used. `execution_optimistic=false` is the provider's report that execution is not merely optimistically accepted, not an independent verification performed by your script.

The execution block's ordered `transactions` array establishes that endpoint's claimed ordering. The payload's execution hash links the two views; its **beacon root** is a different hash. Execution `miner` is the historical RPC field name for the fee recipient in this PoS block, not a claim that mining occurred or that the fee-recipient address identifies the proposer. Header roots, receipt roots and state roots bind structures; reading them is not recomputing them.

You can try `cast rpc --rpc-url https://ethereum-rpc.publicnode.com eth_getTransactionReceipt` with a hash from the array to inspect an individual execution. In the checked historical case the provider returned `null` for the first three receipts, even while serving the block. The saved subset records that limitation. Do not call those transactions failed, estimate each transaction's actual fee from base fee alone, or divide total gas by 80 and call it every transaction's gas. Individual receipt gas/effective price and transaction evidence are needed for per-transaction reconciliation. A provider with suitable historical receipt access may supply them; local receipts already taught the field interpretation.

Which interface supplies what?

| Evidence | Execution API | Consensus API / other context |
|---|---|---|
| Execution number/hash, transaction list, gas/base fee/fee recipient | Yes, block record | Also appears partly inside payload |
| Per-transaction gas/status/effective price | Receipt, when retained | Not supplied by merely reading a beacon proposal |
| Slot and proposer validator index | Not ordinary execution block fields | Beacon block message |
| Beacon block root and canonical flag | Not execution block hash | Beacon header response |
| Finality/optimistic flags | Some execution block tags convey consensus-informed views | Beacon response/consensus evidence; provider trust remains |
| Builder or relay identity | Not established by the basic block alone | May require external market evidence with additional assumptions |

[Beacon API specifications](https://ethereum.github.io/beacon-APIs/) and [execution APIs](https://github.com/ethereum/execution-apis) document these separate interfaces. Provider URLs are examples of access, not protocol requirements or endorsements. Both observations above came from the same provider organization: agreement is useful consistency evidence, not independent-source consensus verification. Establishing finality yourself would require verifying the relevant consensus history/ancestry under a trust model; the script only records the endpoint's claims.

If rate-limited or disconnected, preserve the error and use the committed subset with its retrieval date/source URLs. Label your work **recorded-source analysis**, not fresh observation. Missing JSON keys can mean a different fork/schema or an error body; inspect the response and selected API version rather than assigning zeros. A missed slot may have no block at all. These access and schema limits are part of operating a reliable reader, not prerequisites you must discover by trial and error.

## Further knowledge checks

1. Explain the sequence from signing through admission, candidate execution, proposal, peer validation, fork choice and finality. Which role is optional infrastructure? (§1.3.8)
2. Why can three pool entries coexist with no receipts? Which action caused inclusion in the manual lab? (§1.3.9)
3. Why did the highest-tip Alice transaction not execute first? Can a fee policy make a nonce gap valid? (§1.3.9)
4. What is the difference between an execution block number, beacon slot, execution hash and beacon root? (§1.3.10)
5. Which fee/proposer/finality claims can and cannot be made from the recorded mainnet evidence? (§1.3.10)

Complete the [independent exercise](exercises/lesson03/lesson03.md) and [module assessment](assessment.md). Next: [Module 02 — RPC and ABI](../module02-rpc-and-abi/README.md).
