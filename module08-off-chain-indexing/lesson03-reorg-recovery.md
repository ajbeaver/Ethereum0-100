# Lesson 8.3 — Recover a projection when history changes

**Module:** [08 — Off-chain Indexing](README.md)

**Prerequisites:** Lessons 8.1–8.2, Module 01's block/receipt evidence and Module 04's report/deployment workflow. You have a journal/projection/checkpoint design and know how a database batch commits. No production consensus implementation is assumed.

## Objectives and the recovery claim

Detect when a checkpoint no longer identifies the endpoint's current chain, distinguish a replaced suffix from a missing deployment, rebuild safely for the short lab, and reconcile a projection against the same onchain snapshot. The objective is not simply to make the script run after deleting its database.

## 8.3.1 — A checkpoint claims a particular history prefix

A checkpoint `(height H, hash X)` says the accepted journal and projection describe history through block X. Before resuming, query block H and compare the full hash. If the hash differs, the height is missing, or the endpoint cannot provide it, do not present the old projection as current. A timeout is unresolved availability; a different returned hash is inconsistent history. Neither is a successful empty range.

An event-less block still participates in this claim. The absence of a deposit event at H does not make its block identity irrelevant: later ancestry depends on it. While accepting a batch, compare returned log block hashes with the headers you accepted and recheck the ending hash before committing. The chain may change immediately afterward, so repeat the check next time. These are endpoint-consistency checks, not proof an untrusted service is honest.

A production indexer may find a common ancestor, delete the orphaned journal/projection suffix and replay. That requires retaining enough ancestry and undo information. Our short local chain permits a simpler policy: verify deployment identity and rebuild everything after it. State that policy rather than pretending a full rebuild is efficient for every production history.

## 8.3.2 — Worked divergence without changing the deployment

Suppose creation is in block 4. A report in block 5 sets ID 2 to 11, and a later report in block 6 sets it to 19. The index reaches `(6, X)` and displays 19. A replacement suffix retains block 4 but now contains a block 5 reporting 23 and no block 6 yet. The endpoint's head is 5, so the old checkpoint is not a possible current prefix.

The repair is not to append 23 to the old view while leaving 19's orphaned event in the journal. First mark the old projection stale. Verify that creation block/code still match. Build a new journal/view from current canonical evidence starting at creation, then atomically accept the replacement state and new checkpoint. The final latest value must reflect only retained/new canonical reports. A deleted database followed by redeployment demonstrates a new installation, not recovery under the original deployment.

Keep detection, recovery and verification separate in the report. Detection names the mismatch; recovery explains which evidence was discarded/replayed; verification compares the result with an independent expectation or getter at the indexed block. A successful “rebuild” log line proves none of those by itself.

## 8.3.3 — Guided Anvil suffix replacement

Use a fresh loopback Anvil with the course's pinned Cancun hardfork and ordinary automining. Deploy the textbook SignalFeed in a separate demo project and set `FEED`/`RPC_URL`/`ALICE`. Record its creation receipt/block/code before proceeding. The feed emits reports; no persistent reading getter is required for this demonstration.

Take a snapshot **after deployment**:

```bash
cast rpc --rpc-url "$RPC_URL" evm_snapshot
```

Anvil returns a snapshot identifier such as `"0x0"`; record your actual identifier without copying JSON quote characters. A snapshot captures this process's chain state. It is not a chain block, backup of your SQLite file or mainnet recovery point.

```bash
SNAP='PASTE_ACTUAL_SNAPSHOT_ID'
OLD=$(cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked --async \
  "$FEED" 'publish(uint256,uint256)' 2 11)
cast receipt --rpc-url "$RPC_URL" "$OLD"
```

Retrieve the report's range using Lesson 8.1 and index it through Lesson 8.2's transaction boundary. Save the checkpoint height/hash, raw report and projected value outside node memory. Now restore:

```bash
cast rpc --rpc-url "$RPC_URL" evm_revert "$SNAP"
NEW=$(cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked --async \
  "$FEED" 'publish(uint256,uint256)' 2 23)
cast receipt --rpc-url "$RPC_URL" "$NEW"
```

Expect `evm_revert` to return `true`. The new report uses different calldata, making the replacement transaction/history distinguishable. Snapshot IDs are process-specific and restoration can invalidate snapshots; if restore returns false, stop and recapture a correctly staged experiment. Do not continue as if it succeeded. Compare the checkpoint's old hash with the current hash at that height and compare old/new receipts. A replay should exclude the old report and include the replacement. Record expected values yourself before observing the result.

This is a controlled simulator history replacement, not a reproduction of distributed validator voting or the economic probability of a mainnet reorg. It tests your indexer's response to changed evidence. A full Anvil restart is a separate case because it can remove the contract itself.

## 8.3.4 — Detect a stale deployment before replay

A deployment record binds chain ID, address, creation transaction, creation block number/hash and observed runtime-code hash. Module 09 develops a machine-readable manifest; here retain those fields in notes. Query code and creation receipt/current creation block before rebuilding. Code absence or mismatched creation history means the old deployment is not established. Refuse to replay its identity against a reset node.

Even matching chain ID/accounts do not establish a run: Anvil deliberately reuses them. Code presence alone is also insufficient because an address may be reused with the same runtime code but different initialization/history. Keep creation provenance and initialization expectations together. Rebuilding from an invalid creation point can give a perfectly consistent database for the wrong application.

A validation function should return a reasoned result: valid identity, stale/mismatched identity, or unavailable evidence. Do not classify an RPC outage as a legitimate new deployment, and do not automatically redeploy as a side effect of a read-only index command.

## 8.3.5 — Reconcile at one block

A projector's view at H must be compared with contract getters at H, not `latest` when later actions may have occurred. Capture the current hash at H, perform the pinned getter reads, then recheck that hash. Discard a comparison if the hash changed. Show the indexed height/hash and lag relative to the head.

For an event-only SignalFeed, the independent oracle is the sequence of canonical reports and your manually predicted latest-value table. For a contract with persistent getters, use `cast call --block "$HEIGHT"` as taught in Modules 02–04. For Lab Escrow, compare each deposit and each owner's credit as well as aggregates; equal total credit can conceal the wrong owner. A correctly shaped log is not sufficient to justify an impossible state transition.

The comparison establishes agreement between your projection and the endpoint's selected onchain state under the recorded schema. It does not establish production finality or independent correctness if both your manual oracle and projector copied the same mistake. Use a different representation, such as a transition table, for the expected result.

## 8.3.6 — Failure policy and knowledge checks

Stop importing on malformed logs, impossible transitions, conflicting duplicate identity or unverified deployment. Retry a temporary read failure without advancing progress. On a checkpoint mismatch under a valid retained deployment, invoke the documented rebuild policy. Keep the old evidence until the new result is verified; deleting everything first destroys the explanation of what changed.

Explain why an empty range needs a hash checkpoint; trace the example's orphaned value; distinguish a snapshot suffix replacement from full reset; and state what a getter comparison at a different height would get wrong. If your experiment produces identical hashes, confirm calldata/history actually differed and that restore succeeded. If a provider cannot serve historical getters, report that capability limit rather than comparing to current state and calling it pinned.

Complete the [recovery exercise](exercises/lesson03/lesson03.md) and [assessment](assessment.md). Next: [Module 09](../module09-networks-and-operations/README.md). References: [Anvil RPC controls](https://getfoundry.sh/anvil/reference/), [Ethereum JSON-RPC](https://ethereum.org/developers/docs/apis/json-rpc/). Command behavior checked on Foundry 1.10.1; record actual versions with your work.
