# Lesson 10.3 — Prove the system's behavior and hand it off

**Module:** [10 — Lab Escrow Capstone](README.md)

**Prerequisites:** Lessons 10.1–10.2, Module 05 tests/traces/fuzz/invariants, Module 06 threat/accounting review, Module 08 recovery and Module 09 runbooks. No production deployment or real funds are required.

## Objectives and the acceptance argument

Deliver a project another learner can build and demonstrate from a clean local state. Support claims with named tests and reproducible chain/database evidence. Explain what the finished system does not establish. Completion is an end-to-end argument from authorized intent through execution, logs, persisted evidence, projected obligations and reconciliation.

## 10.3.1 — Checkpoint J: independent expectations before execution

Start with a hand-worked table, not output copied from your implementation. For the teaching scenario below, Alice opens 7 wei for Bob and 11 for Carol. Alice releases the first before its deadline and refunds the second at/after its deadline. Settlement changes ownership of obligations without moving ETH out of the contract.

| Completed action | First state | Second state | Active wei | Unpaid wei | Vault wei |
|---|---|---|---:|---:|---:|
| Both opens | Active | Active | 18 | 0 | 18 |
| First released | Released | Active | 11 | 7 | 18 |
| Second refunded | Released | Refunded | 0 | 18 | 18 |
| Bob withdraws | Released | Refunded | 0 | 11 | 11 |
| Alice withdraws | Released | Refunded | 0 | 0 | 0 |

Bob's credit is 7 after release; Alice's is 11 after refund; Carol has no credit in this path. A final zero balance alone would not detect credits assigned to the wrong owner or an incorrect intermediate state. Your independent exercise must choose different values/roles and derive its own table. Keep payer wallet balance changes separate from vault principal: the payer also pays execution fees.

Identify each expected event and its emitter/topic/argument order. If two actions occur in one block or a recipient callback opens a new deposit, replay still follows transaction/log order. A deposit's ID and owner must not be inferred from the order in which HTTP responses happened to arrive.

## 10.3.2 — Checkpoint K: a clean-room demonstration

Create a project README listing operating-system assumptions, Python and Foundry versions, compiler/optimizer/EVM target, dependency revision, source revision, setup/build/test commands and exact starting state. A **clean-room run** begins with a fresh local node and a new database/project output location, without inherited deployments or shell variables. It need not erase earlier coursework.

Follow this sequence, supplying your actual project commands rather than copying nonexistent script names:

1. Start a fresh loopback Anvil pinned to Cancun; confirm chain/account/height state.
2. Build and run named contract tests. Deploy once and generate the manifest from actual creation/runtime evidence.
3. Validate the manifest, simulate intended actions, and execute opens plus both settlement paths. Save hashes/receipts and getter snapshots.
4. Import the event ranges, display indexed height/hash, and reconcile the projection with getters at that same block.
5. Withdraw credits, including an alternate recipient where supported. Reconcile after each meaningful transition, not just at final zero.
6. Replay identical evidence and rebuild from the journal; show unchanged logical state.

Keep commands, actual outputs, your expected table and discrepancy analysis in `demo.md`. A command that merely prints “OK” is insufficient when another reader cannot determine what was checked. A failed observation corrected transparently is better evidence than an edited happy-path transcript.

## 10.3.3 — Checkpoint L: security tests must demonstrate a useful system

A rejecting recipient should cause its withdrawal to revert while preserving its owner's credit and all accounting. Another user's settlement/withdrawal must still progress. A malicious callback must not obtain more than its entitlement; include an honest depositor's separate funds so a double-payment defect would be visible. Test same-function and relevant cross-function callbacks according to your threat model, not only one guessed attack shape.

Test payer-only release/refund, exact deadline, invalid inputs, unknown IDs, repeated settlement and withdrawal with no credit. On every rejected transition assert unchanged records, credits, aggregates and relevant balances. Use traces to locate the first violated invariant rather than treating any revert as proof the intended guard worked.

Fuzz bounded amounts and action sequences after defining invariants. Explain the generated domain and which actions actually reached execution. A stateful invariant suite that rejects every action is weak evidence of useful behavior. Add successful examples and coverage observations. Passing tests explore a finite configured domain; they are not a proof of all possible programs or a production audit.

Demonstrate unsolicited assets without inventing user credit. For a controlled local observation you can adjust the Anvil balance:

```bash
cast rpc --rpc-url "$RPC_URL" anvil_setBalance "$ESCROW" 0x100
cast balance --rpc-url "$RPC_URL" "$ESCROW"
```

This sets the address's total balance to 256 wei; it does not add 256 or create a deposit. Use only in an isolated experiment whose required liabilities are below that amount, record the prior balance and then inspect credit/aggregate getters. It is a development-state control, not a user payment method or a production attack. A Foundry `vm.deal` fixture can make the same accounting point in a test. Keep this separate from the ordinary clean-run table so altered assets do not confuse its expectations.

## 10.3.4 — Checkpoint M: prove history recovery, then identity refusal

Take an Anvil snapshot after deployment and before an indexed operation. Create/index a suffix, retain its checkpoint and expected projection, restore the snapshot, and produce a genuinely different suffix. The indexer should detect mismatch, verify retained creation identity, rebuild and reconcile only the replacement history. Retain old/new block hashes, receipts, journal membership and projected states.

A separate full restart should make the old manifest fail before import/write. Show the error with unchanged indexer progress and no transaction submission. A tool that silently redeploys or overwrites the manifest has changed identity instead of checking it. Neither case establishes a mainnet reorg probability or finality policy; Anvil supplies controlled changed evidence.

If a receipt is unavailable, display unknown/pending/stale as justified by evidence. Do not label missing as status 0. If source blocks change after cached UI success, reconcile dependent application views before triggering irreversible offchain actions. The capstone's local runbook demonstrates the policy branches; production settlement requires chain-specific consensus evidence.

## 10.3.5 — Handoff files and the evidence they support

The project README explains how to run it. `design.md` records ABI/getter/event schemas, state/authority model, ordering assumptions and implementation choices. `threat-model.md` names protected assets, actors, trust boundaries, invariants, admitted/excluded behaviors and residual risk. `demo.md` retains reproducible observations and recovery cases. The manifest connects the build/source to one actual deployment without storing secrets.

Add a compact requirement→test/evidence table. A reviewer should find the exact test name or command/output section for every required transition, rejection case, callback, accounting invariant, decoder check, duplicate/empty import, failed-batch rollback, suffix recovery and reset refusal. “Covered by tests” without a location is not a useful map.

A minimal failure report identifies source/dependency versions, initial state, transaction input and sender, receipt/block, the first expected/observed disagreement, replay input and the command reproducing it. If the error could be in the decoder rather than contract, retain raw logs. If it could be history, retain hashes and manifest evidence. This makes upstream documentation/test contributions possible without publishing a complete student's implementation as a course answer key.

## 10.3.6 — State the limits and the next direction

The supported system is local, single-chain, native-ETH, with specified actors and a single-writer standard-library indexer. It excludes production key custody, upgrade administration, token quirks, bridges, distributed database writers and protocol client implementation. No project badge or successful demo removes the need for independent security review before real funds.

The [post-foundation roadmap](../docs/post-foundation-roadmap.md) offers separate application/wallet, infrastructure, security and research routes. Use your capstone's evidence to identify a prerequisite gap, not as proof you can safely operate every Ethereum component. Modern feature status also changes: distinguish activated behavior, library/standard conventions and proposals when extending the architecture.

Before the [final exercise](exercises/lesson03/lesson03.md) and [assessment](assessment.md), explain which bug a final-zero-only check would miss, how a rejected recipient can retain credit without blocking others, how suffix recovery differs from clean installation, and what your tests cannot establish. Completion means those claims are supported, not merely that the code compiles.
