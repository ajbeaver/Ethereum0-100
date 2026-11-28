# Lesson 4.1 — Publish and decode an event interface

**Module:** [04 — Contract Interfaces](README.md)\
**Prerequisites:** Modules 02–03: ABI words, deployment, callers, receipts and rollback. Use a new textbook project and local Anvil; no event-indexing framework is assumed.

## Outcomes

Distinguish logs from storage, decode signature/indexed/data regions, retrieve a bounded event history through RPC, and identify why a plausible event requires emitter and chain context before an application relies on it.

## 4.1.1 — A log is a transaction observation

A successful execution can emit **logs**, structured receipt records intended for external observers. A log has an emitting contract address, a sequence of **topics**, and unlabelled byte **data**. A Solidity **event** declaration supplies the schema that gives those bytes meaning. Events do not automatically create or update storage. Solidity execution cannot query its past receipt logs as though they were a mapping.

For a non-anonymous event, topic zero is the full 32-byte Keccak-256 of its canonical signature. This is different from a function selector's four-byte prefix. Static `indexed` arguments occupy subsequent 32-byte topics in declaration order; non-indexed arguments are ABI encoded in data. The event parameter names and `indexed` keyword do not enter the canonical signature text, but indexing changes where values appear.

## 4.1.2 — A complete demonstration producer

Create `signal-demo` with the standard project/configuration from Lesson 3.1. Write `src/SignalFeed.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;

contract SignalFeed {
    event Sampled(uint256 indexed sensor, address indexed sender, uint256 measurement);

    function publish(uint256 sensor, uint256 measurement) external {
        emit Sampled(sensor, msg.sender, measurement);
    }

    function publishThenFail(uint256 sensor, uint256 measurement) external {
        emit Sampled(sensor, msg.sender, measurement);
        revert("discard sample");
    }
}
```

`emit` appends a log to the current execution's journal. `msg.sender` records the immediate caller, not a user-supplied writer label. No persistent sample mapping exists, so a successful publication leaves no getter to read. `publishThenFail` illustrates rollback rather than a production design. String-based revert reasons are another diagnostic format; Module 05 contrasts them with custom errors.

Build and deploy this complete textbook contract:

```bash
forge build
forge create --rpc-url "$RPC_URL" --from "$ALICE" --unlocked --broadcast \
  src/SignalFeed.sol:SignalFeed
```

Set `FEED` to the returned address and `CREATION_TX` to its transaction hash. Do not reuse another chain's deployment. Capture a publication and its raw receipt:

```bash
SAMPLE_TX=$(cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked \
  --async "$FEED" 'publish(uint256,uint256)' 6 19)
cast receipt --rpc-url "$RPC_URL" "$SAMPLE_TX"
cast rpc --rpc-url "$RPC_URL" eth_getTransactionReceipt "$SAMPLE_TX"
cast keccak 'Sampled(uint256,address,uint256)'
```

Expect success and one log at `FEED`. Its first topic matches the computed full hash, topic 1 encodes sensor 6, topic 2 encodes Alice's address padded on the left, and data encodes measurement 19 (`0x13`) in one word. Actual hashes and addresses belong to your run; retain the raw values rather than copying a representative placeholder.

## 4.1.3 — Decode one record deliberately

The raw receipt includes transaction/block identity, status, and a `logs` array. Each log's `address` is the emitter, not necessarily transaction sender. `transactionIndex` identifies the transaction's position in its block; `logIndex` orders logs in that block. Decode quantities as integers rather than lexicographically sorting their hex strings.

| Region | Meaning in this producer | Validation before interpretation |
|---|---|---|
| address | SignalFeed instance | Matches intended deployment/network |
| topic 0 | Full Sampled signature hash | Exact expected hash |
| topic 1 | sensor integer | Exactly one 32-byte word |
| topic 2 | sender address | One word with expected zero padding and 20-byte address |
| data | measurement integer | Exactly one non-indexed word |

Use the integer method from Module 02 for sensor/measurement. For the address, inspect the last 40 hex digits after validating the leading padding. A schema mismatch should be rejected, not “fixed” by slicing until it looks plausible.

Indexed dynamic types, such as `string indexed label`, use a hash of a special encoding rather than recoverable text. A topic can support matching a known value without revealing the original string. Put reconstructible information in non-indexed data when observers need the value itself.

## 4.1.4 — Query logs independently of a known receipt

A receipt lookup starts from a transaction hash. An indexer often starts from a deployment and block range. `eth_getLogs` accepts a filter object with emitter, inclusive block range and positional topics. Capture bounds from your run, convert decimal heights to RPC quantities, then query:

```bash
DEPLOY_HEIGHT=$(cast receipt --rpc-url "$RPC_URL" "$CREATION_TX" blockNumber)
END_HEIGHT=$(cast block-number --rpc-url "$RPC_URL")
FROM_HEX=$(cast to-hex "$DEPLOY_HEIGHT")
TO_HEX=$(cast to-hex "$END_HEIGHT")
TOPIC=$(cast keccak 'Sampled(uint256,address,uint256)')
cast rpc --rpc-url "$RPC_URL" eth_getLogs \
  "{\"address\":\"$FEED\",\"fromBlock\":\"$FROM_HEX\",\"toBlock\":\"$TO_HEX\",\"topics\":[\"$TOPIC\"]}"
```

`cast to-hex` converts a decimal quantity; it is not used on hashes or addresses. This query selects the producer and event signature. To restrict the first indexed argument too, supply its 32-byte ABI word as the second topics entry. `cast abi-encode 'f(uint256)' 6` produces that word without a selector; use `cast abi-encode --help` to inspect installed syntax. A `null` topic entry means any value at that position, not a null onchain field.

Expect an array containing the same publication log. An empty array means no matching logs under those filters/range, not proof that the whole chain has no such event. A provider may cap ranges or retain only some history. Use bounded queries and preserve errors; never replace a failed query with an empty successful result.

## 4.1.5 — Rollback and emitter identity

Simulate `publishThenFail(uint256,uint256)`: the node reports a revert, and no committed receipt/log exists for that simulation. To demonstrate included rollback on local Anvil, explicitly supply a gas limit so the client need not reject during estimation:

```bash
FAIL_TX=$(cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked \
  --async --gas-limit 100000 "$FEED" 'publishThenFail(uint256,uint256)' 6 20)
cast receipt --rpc-url "$RPC_URL" --async "$FAIL_TX"
```

On the course's Anvil version, expect an included status-0 receipt with no surviving log from the reverted emission. Capture actual behavior; a node may reject earlier under another configuration. Supplying gas here enables a deliberate local failure, not a recommendation to bypass a production wallet's warnings.

Another contract can declare and emit the same signature with invented values. Signature filtering alone does not prove an escrow transition. Restrict emitter and network/deployment identity, then reconcile events with the application's promised state semantics. A correct event can also become noncanonical if its block is replaced.

## 4.1.6 — Stable interfaces for future observers

The independent exercise defines a different producer: `ReadingFeed.report(uint256 id,uint256 value)` emits `ReadingSet(uint256 indexed id,address indexed writer,uint256 value)` with `writer = msg.sender`. It requires no stored getter. This explicit schema will be reused in later exercises, while Module 08's textbook demonstration can use the complete SignalFeed above without depending on your submitted implementation.

An event should include enough historical facts for a later observer to reconstruct the promised action. A log saying only “record changed” can force a getter read at a later, mismatched state. The event remains an implementation promise, not enforcement: tests must compare it to storage/accounting where those effects are promised. Lab Escrow's event contract is part of its public interface.

## Checks and troubleshooting

Explain why the demonstration emits history without storing a reading. Distinguish topic zero from the four-byte selector. Explain why an address filter matters and why reverted logs disappear. Predict how filtering sensor 6 differs from filtering a measurement stored only in data.

For no logs, check emitter, inclusive range and topic positions. For malformed decoding, check the exact signature and indexed fields. For a failed send, distinguish estimation rejection from an actual failed receipt. For changed block hashes, reconcile canonicality before treating cached logs as current history.

References checked 2026-11-27: [Solidity events](https://docs.soliditylang.org/en/v0.8.30/contracts.html#events), [ABI events encoding](https://docs.soliditylang.org/en/v0.8.30/abi-spec.html#events), [RPC log filtering](https://ethereum.org/developers/docs/apis/json-rpc/#eth_getlogs).

**Next:** [Exercise 4.1](exercises/lesson01/lesson01.md), then [Payable calls](lesson02-payable-calls.md).
