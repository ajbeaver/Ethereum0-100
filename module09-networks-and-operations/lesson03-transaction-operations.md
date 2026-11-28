# Lesson 9.3 — Operate once, reconcile uncertainty, monitor evidence

**Module:** [09 — Networks and Operations](README.md)

**Prerequisites:** Lesson 9.1's identity guard, Lesson 9.2's production/settlement boundaries, Module 02 simulation and Module 01 transaction/nonces. Recreate textbook Counter if necessary; no student exercise files are assumed.

## Objectives and the operational unit

Build a runbook that another operator can execute from a known state, reconcile a missing response without creating duplicate business operations, and monitor evidence with explicit failure branches. A runbook is a decision procedure, not merely a successful shell transcript.

## 9.3.1 — The operation outlives the terminal

A timeout tells the client that it did not obtain an answer. The request might never have reached the node, might be pending, or might already be included. Closing a terminal does not reverse an accepted transaction. Exported shell variables do not constitute durable state; retain request parameters, intended sender/nonce, available hash and output before relying on a later lookup.

Define the business operation first: “increase this counter once” or “open one deposit with these parties and amount.” A transaction is one attempt to realize that intent. A second valid transaction can repeat the intent. The chain cannot infer that an ordinary second open was an accidental retry unless the application has an explicit idempotency mechanism.

There are separate stages:

| Stage | Available evidence | What remains to check |
|---|---|---|
| Prepared | Validated manifest, intended sender/value/calldata/nonce | Authorization and submission |
| Submitted | Signed request/hash or submission record | Inclusion and current history |
| Included | Receipt, block identity, execution status | Intended application effect and settlement policy |
| Reconciled | Pinned state/events match expected operation | Required canonicality/finality and downstream actions |

Do not call a prepared simulation “submitted,” a returned hash “executed,” or a receipt “final” without the additional evidence. This vocabulary is useful both for UI states and incident reports.

## 9.3.2 — Worked Counter operation with a recovery record

Create a new textbook Counter deployment and manifest, then run your read-only identity checker. Capture its initial value at a fixed height. For a Counter initialized to 20, predict 21 after one successful increment. Use the actual initialization and observation from your run rather than assuming 20.

```bash
BEFORE=$(cast block-number --rpc-url "$RPC_URL")
cast block --rpc-url "$RPC_URL" "$BEFORE" --field hash
cast call --rpc-url "$RPC_URL" --block "$BEFORE" "$COUNTER" 'value()(uint256)'
cast nonce --rpc-url "$RPC_URL" --block latest "$ALICE"
cast call --rpc-url "$RPC_URL" --from "$ALICE" "$COUNTER" 'increment()'
TX=$(cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked --async \
  "$COUNTER" 'increment()')
printf '%s\n' "$TX"
```

The `cast call` simulates increment and discards changes. Its empty successful return does not mean the simulation changed storage. The send is a separate authorization/execution request. Save `TX` durably with sender/destination/input/nonce and the manifest path; do not repeat the send to obtain a prettier transcript.

Now act as if the send's terminal response had been lost after recording the hash elsewhere. Use read-only reconciliation:

```bash
cast tx --rpc-url "$RPC_URL" "$TX"
cast receipt --rpc-url "$RPC_URL" --async "$TX"
HEIGHT=$(cast receipt --rpc-url "$RPC_URL" "$TX" blockNumber)
cast block --rpc-url "$RPC_URL" "$HEIGHT" --field hash
cast call --rpc-url "$RPC_URL" --block "$HEIGHT" "$COUNTER" 'value()(uint256)'
```

On an idle automining node expect successful inclusion and one increment. Match sender, target, input and nonce in the transaction, match receipt/block hash, then compare the pinned getter with the predicted state. A larger current value could reflect another legitimate operation; the value alone does not identify your transaction. Block `HEIGHT` may contain other transactions too, so application attribution eventually uses both receipt/events and state context.

The missing-response scenario is simulated by withholding the response from the operator, not by asserting a network outage that did not occur. Label the experiment honestly. Production transport failures can be harder because no hash may have been captured.

## 9.3.3 — Reconcile without a hash

If no hash survives, inspect the intended sender nonce, available transaction records and application evidence. A latest nonce advancing shows that some transaction consumed a position, not which operation. The node's pending count is local and cannot prove global absence. A matching amount in an unrelated deposit is insufficient attribution; compare full parties, destination, input, application ID and creation events where available.

Three actions often called retry are different:

- Repeating a receipt/getter query is read-only and does not create a new transaction.
- Rebroadcasting identical signed bytes keeps the same hash and nonce.
- A replacement changes transaction terms at the same sender nonce under acceptance rules; a new nonce creates a distinct transaction.

Do not construct a replacement merely to discover the status of the first request. Preserve uncertainty when evidence is insufficient and require an operator decision under the documented policy. The local unlocked send path does not automatically retain signed bytes for safe rebroadcast; if a tool needs that feature, it must explicitly preserve and protect the submission artifact.

Business idempotency is separate. Lab Escrow rejects repeated settlement because the deposit is terminal, but allows a new open with a new ID. A timed-out opening can therefore duplicate a valid obligation. The runbook should require reconciling the original operation before preparing another open, not rely on a final “already settled” guard that applies to a different action.

## 9.3.4 — Monitoring should name the failed assumption

Track current endpoint/chain identity, deployment validity, head number/hash, transaction age/status, sender nonce expectations, indexed height/hash, indexing lag and reconciliation differences. Include a timestamp and source for observations. A timestamp measures when your tool checked, not when the network finalized an action.

For each alert define the next safe read-only action. If head progression stops, first check connectivity and synchronization rather than submitting a replacement. If index lag grows while the chain advances, inspect import failures/range limits. If a creation receipt disappears, freeze writes and investigate endpoint/reset identity. If a receipt becomes noncanonical, reconsider any cached application success and downstream fulfillment.

Availability and correctness differ. A dashboard that always responds with stale cached data is available but misleading. Show stale/reconciling/unverified states explicitly. Keep secrets out of logs; public addresses, hashes and manifest identifiers are enough for most investigations. Do not log production signed payloads or service credentials casually because the Anvil demo uses known disposable accounts.

In actual block-production operations, distinguish execution-client health, consensus-client health, validator signing, relay service, builder delivery and L2 sequencer state. These components have different failure and recovery procedures. Anvil can test request/status/indexing branches, not distributed proposal duties, slashing safety or real relay-market reliability.

## 9.3.5 — Build a reproducible runbook

Start with scope and prerequisites, then list initial state and variables. Give commands with expected output shape and interpretation. At every write, name what will be authorized and what evidence will be saved. Include negative checks before the happy path: wrong chain, wrong address and stale manifest should stop before sending.

A useful handoff includes tool/build versions, source revision, manifest, request inputs, transaction hashes/receipts, block identities, expected state transitions and recovery decisions. A recipient should reproduce a failure without inheriting your terminal's variables or guessing which contract instance you meant. Do not overwrite prior evidence; label runs separately.

Use a separate directory per lab and standard output files you deliberately create. The public repository allowlist protects student work, but you should still avoid storing real keys in the course tree. A command named `inspect` should be visibly read-only in code and usage. A command named `resume` should document whether it reads, rebuilds a local database, or broadcasts; those have different consequences.

## Troubleshooting and knowledge checks

An empty simulation return may be successful void execution, not missing data. A successful receipt plus unexpected state needs application investigation rather than automatic resubmission. A fee mismatch needs actual receipt terms and the selected chain's fee model, not an assumption copied from an L1 transfer. An unavailable provider needs a documented retry/source policy, not a fabricated zero balance.

Explain why nonce advancement cannot identify a timed-out deposit; describe the evidence saved before/after a write; contrast receipt polling with transaction retry; and design one alert that distinguishes endpoint outage from stale index state. Then complete the [operations exercise](exercises/lesson03/lesson03.md) and [assessment](assessment.md).

Next: [Lab Escrow capstone](../module10-lab-escrow-capstone/README.md). References: [Ethereum transactions](https://ethereum.org/developers/docs/transactions/) and [execution API specifications](https://github.com/ethereum/execution-apis). Operational source distinctions checked 2026-11-27; follow selected client/network versions for real deployments.
