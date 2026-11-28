# Lesson 2.2 — Simulate an operation without committing it

**Module:** [02 — RPC and ABI](README.md)\
**Prerequisites:** [Lesson 2.1](lesson01-json-rpc-requests.md), Module 01 transaction/receipt concepts, and the local node/account variables. No contract source is needed yet.

## Outcomes

Construct a complete `eth_call`, interpret empty success and execution failure, compare simulation with broadcast using balances/nonces/receipts, and identify inputs or state that can invalidate a preflight prediction.

## 2.2.1 — A simulation is execution with discarded effects

A read request asks a question about state. **Simulation** can do more: `eth_call` executes a proposed message against a chosen state and block context, returning its output or failure while discarding changes. A function need not be a getter to be simulated. It can attempt writes or value movement internally, but those effects are not committed to chain history.

A **message call** specifies a target, sender, input bytes, value and execution context. It is not necessarily a signed transaction. In simulation, setting `from` asks what would happen *if* that account called. It does not prove control of the account. The node does not need the user's signature to answer a hypothetical. A simulation may therefore reveal public behavior without authorizing it.

A broadcast transaction is different: the node processes an authorization and, if included, execution affects committed state. Its receipt provides inclusion and execution evidence. A simulated success is a useful preflight result, not a deposit receipt, signature proof or settlement guarantee.

## 2.2.2 — Work through a native-ETH call

Start with a fresh quiet Anvil and choose Alice/Bob as distinct plain accounts. Capture a common height, Bob's balance and Alice's nonce:

```bash
AT=$(cast block-number --rpc-url "$RPC_URL")
cast balance --rpc-url "$RPC_URL" --block "$AT" "$BOB"
cast nonce --rpc-url "$RPC_URL" --block "$AT" "$ALICE"
cast rpc --rpc-url "$RPC_URL" eth_call \
  "{\"from\":\"$ALICE\",\"to\":\"$BOB\",\"value\":\"0x2\",\"data\":\"0x\"}" latest
cast balance --rpc-url "$RPC_URL" "$BOB"
cast nonce --rpc-url "$RPC_URL" "$ALICE"
cast block-number --rpc-url "$RPC_URL"
```

The call object is JSON. `from` sets the hypothetical immediate sender, `to` chooses the target, `value` is two wei as a quantity, and `data` is empty byte data. The separate `latest` argument chooses simulation state; it is not part of the call object. The escaped double quotes let the shell insert account variables. Cast prints the RPC result without the full JSON-RPC envelope.

Expect an empty byte result `0x` (some Cast versions quote JSON strings), unchanged balances and nonce, and no new block from these reads. Bob has no ordinary runtime code in this fixture, so there is no encoded function return value. Empty success must not be confused with a `null` missing receipt or with a zero numerical return value. Keep your own before/after evidence rather than merely asserting “simulation changes nothing.”

Now broadcast the same two-wei intent:

```bash
TX=$(cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked \
  --async --value 2wei "$BOB")
printf '%s\n' "$TX"
cast receipt --rpc-url "$RPC_URL" "$TX"
cast balance --rpc-url "$RPC_URL" "$BOB"
cast nonce --rpc-url "$RPC_URL" "$ALICE"
```

On default automining, the receipt reports success, Bob gains two wei and Alice's nonce advances by one. Alice also pays the actual execution fee; use Module 01's reconciliation if comparing her balance. You now have a transaction identifier, inclusion block and status rather than only return bytes. The same intended value does not make these evidence types interchangeable.

## 2.2.3 — What context must be preserved?

Suppose a contract grants release authority only to its payer. A simulation using the payer can pass while a real send from another account fails. A simulation at one height can pass while a later transaction finds the record already settled. Code need not change for outcomes to differ; storage or execution time can change.

Record target, sender, calldata, attached value, selected block identity and relevant gas context. Hold all but one factor fixed when investigating a discrepancy. “It worked in the wallet” is not a reproducible preflight record. A useful comparison might ask whether changing only `from` changes the outcome, or whether the same request at two pinned states differs.

Block fields such as timestamp are inputs to contract checks. An escrow deadline is evaluated when the transaction executes, not when the user clicks a button. Transactions selected earlier in the same block can change balances, reserves or record states before yours executes. Simulation does not reserve a position in the future order. Nonces constrain one sender's order but do not lock the global order against other actors.

## 2.2.4 — Estimation and failure

`eth_estimateGas` seeks a gas amount suitable for a call in the node's selected context. It executes a hypothetical request as part of estimation, not a prepaid transaction. For the same plain transfer:

```bash
cast rpc --rpc-url "$RPC_URL" eth_estimateGas \
  "{\"from\":\"$ALICE\",\"to\":\"$BOB\",\"value\":\"0x2\",\"data\":\"0x\"}"
```

Expect a hex quantity that a plain transfer can use, often `0x5208` (21,000) in this fixture. Decode the actual result; estimates are context/tool dependent, and extra transaction features can change costs. Estimation does not mine, consume a nonce or prove that inclusion will succeed later.

For a bounded failure demonstration, simulate a value far above the default sender's funds, for example `0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff`. The node may reject for insufficient balance or invalid execution context; retain its actual error. This is not a mined failure receipt. Do not generalize the exact code/message across providers. In Module 03 you will simulate contract-defined authorization errors, and Module 05 will assert them in tests.

More gas cannot make a false permission check true. Conversely, a gas-related failure must be distinguished from an application revert. Some clients have call gas caps, historical-state limits or different estimation heuristics. Record those limits and do not turn an estimate into a guarantee.

## 2.2.5 — A preflight policy with honest labels

Imagine an escrow client progressing through “prepared,” “simulated,” “submitted,” “included,” and “reconciled.” A passing call supports only “simulated successfully under recorded context.” A transaction hash supports submission tracking. A successful current-canonical receipt supports included execution success. Reading expected events/getters supports the intended application effect. A separate confirmation policy determines when the application may make irreversible external decisions.

If a timeout occurs, repeat read-only inspection before repeating the business action. Do not send a fresh deposit merely because preflight passed and no receipt arrived. Preserve the transaction identifier and nonce where available, then reconcile as taught in Module 01. This separation is valuable for wallets, relayers, indexers and operators alike.

The [official `eth_call` documentation](https://ethereum.org/developers/docs/apis/json-rpc/#eth_call) defines the method boundary. The [execution-apis schemas](https://github.com/ethereum/execution-apis) distinguish fields and client interfaces. Inspect supported parameters before assuming that a hosted service accepts every simulation extension. State overrides and fork simulations are useful advanced tools but outside this lesson's required workflow.

## Knowledge checks and troubleshooting

Explain why a simulated write may succeed without persisting, why `from` is not proof of control, and why `0x` is a legitimate success result here. Predict which artifacts distinguish the broadcast from its preflight. Give two state/context changes that can invalidate a prediction.

If your balance appears changed after simulation, compare selected heights and other transactions before blaming `eth_call`. If your result is an error, retain its layer and message; do not substitute the empty success value. If no estimate is returned, check funds, input validity and function conditions before increasing gas. If an old state is unavailable, report that limitation rather than silently switching to latest.

**Next:** [Exercise 2.2](exercises/lesson02/lesson02.md), then [ABI and calldata](lesson03-abi-and-calldata.md). Primary references checked 2026-11-27.
