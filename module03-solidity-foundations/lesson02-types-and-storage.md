# Lesson 3.2 — Model records and distinguish persistent state from copies

**Module:** [03 — Solidity Foundations](README.md)\
**Prerequisites:** [Lesson 3.1](lesson01-contracts-and-deployment.md), including creating/building a new project and deploying a constructor. No Python object-model analogy is required.

## Outcomes

Choose types for a record, distinguish missing data from legitimate zero values, reason about storage references and memory copies, and observe that a successful computation can leave persistent state unchanged.

## 3.2.1 — Types express the allowed domain

A `uint256` represents a nonnegative integer; `bool` is true/false; `address` identifies an account. A **struct** groups named fields into one record. An **enum** supplies named alternatives represented by integer ordinals starting at zero. A **mapping** associates keys with values. Its keys are not automatically enumerable and it has no built-in length or “all keys” iterator.

Ordinary Solidity 0.8 arithmetic checks overflow/underflow. `uint8` supports 0–255, while `uint256` supports much larger values. Checked arithmetic does not make every conversion safe: narrowing `uint256` to a smaller width can discard high bits. Validate the supported range before a narrowing conversion. Do not choose a tiny amount type merely because classroom examples are small.

An unwritten mapping key reads as the value type's default: zero for integers, false for booleans, zero address for addresses, and zero-valued fields for a struct. It does not throw a “missing key” exception. A default zero can mean “never created” or a legitimate saved zero unless the application distinguishes them.

## 3.2.2 — A complete record demonstration

Create a new `record-demo` project using §3.1.2's layout and configuration. Write `src/RecordDemo.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;

contract RecordDemo {
    enum Status { Missing, Open, Closed }
    struct Entry {
        uint256 amount;
        Status status;
    }
    mapping(uint256 => Entry) internal entries;

    error Exists(uint256 id);
    error NotOpen(uint256 id);

    function add(uint256 id, uint256 amount) external {
        if (entries[id].status != Status.Missing) revert Exists(id);
        entries[id] = Entry(amount, Status.Open);
    }

    function inspect(uint256 id) external view returns (uint256 amount, Status status) {
        Entry storage item = entries[id];
        return (item.amount, item.status);
    }

    function previewAndBump(uint256 id) external returns (uint256 preview) {
        Entry storage live = entries[id];
        if (live.status != Status.Open) revert NotOpen(id);
        Entry memory copy = live;
        copy.amount += 5;
        live.amount += 2;
        return copy.amount;
    }

    function close(uint256 id) external {
        if (entries[id].status != Status.Open) revert NotOpen(id);
        entries[id].status = Status.Closed;
    }

    function echo(string calldata text) external pure returns (string memory) {
        return text;
    }
}
```

This is a local semantics fixture, not an access-controlled ledger. Anyone can add/bump/close a record; real authority is taught next. No ETH is accepted or owed. The example is deliberately different from the exercise's value/existence record and read-only plus-one preview.

`mapping(uint256 => Entry)` says both key and value types. `internal` keeps the mapping accessible in contract code without generating an external getter; `inspect` defines a controlled read interface instead. `Entry(amount, Status.Open)` constructs a struct value. The existence check prevents overwriting a created record, including one whose amount is zero. Closing preserves the record's amount and status history rather than resetting it to default.

`error` declares a structured failure type; `revert Exists(id)` aborts that call with encoded diagnostic data. The next lesson develops authorization/error reasoning. For now, the predicate enforces the rule; the error merely communicates why it rejected.

## 3.2.3 — Data locations describe where the record lives

**Storage** persists in the contract account across transactions. `Entry storage live = entries[id]` makes a local reference to that persistent entry. Assigning `live.amount` writes through the reference. **Memory** is temporary data for the current execution. `Entry memory copy = live` copies the fields; changing `copy.amount` does not update the mapping.

For an existing amount 10, `copy.amount += 5` produces a memory amount 15; `live.amount += 2` leaves persistent amount 12 after successful committed execution. Returning the memory amount does not copy it back. Both steps can execute successfully while referring to different objects.

**Calldata** is the read-only input area for external calls. The `echo` example accepts a string there and returns a memory string. Its `pure` modifier says it does not read or modify contract state; `view` permits state reads but not state modification through ordinary Solidity rules. Modifiers are compiler-enforced interface constraints, not proof that an arbitrary endpoint or target is honest. Ordinary public state remains externally observable regardless of `internal`/`private` source visibility.

A value type assignment such as `uint256 a = b` copies the value. Reference-type assignment requires location reasoning. Arrays, strings and structs can involve storage/memory/calldata; a mapping itself is storage-only. Do not guess behavior from familiar variable names such as `copy`: the declared location determines it.

## 3.2.4 — Observe defaults, simulation and persistence

Build and deploy `RecordDemo` using Lesson 3.1's command, then set `BOOK` to the actual deployed address:

```bash
cast call --rpc-url "$RPC_URL" "$BOOK" 'inspect(uint256)(uint256,uint8)' 91
cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked \
  "$BOOK" 'add(uint256,uint256)' 4 10
cast call --rpc-url "$RPC_URL" "$BOOK" 'inspect(uint256)(uint256,uint8)' 4
cast call --rpc-url "$RPC_URL" "$BOOK" 'previewAndBump(uint256)(uint256)' 4
cast call --rpc-url "$RPC_URL" "$BOOK" 'inspect(uint256)(uint256,uint8)' 4
cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked \
  "$BOOK" 'previewAndBump(uint256)' 4
cast call --rpc-url "$RPC_URL" "$BOOK" 'inspect(uint256)(uint256,uint8)' 4
```

Expect missing ID 91 to return amount 0/status 0, ID 4 after add to return 10/status 1, and the simulation to return 15 without changing the saved 10. After the real send, inspect returns 12/status 1. A transaction receipt does not ordinarily expose a Solidity return value; the simulated 15 and the persisted 12 answer different questions.

Close ID 4 with `close(uint256)` and inspect again: status becomes 2 while amount stays 12. Add a different ID with amount zero and compare it with missing ID 91. Their amounts match, but their statuses differ. Predict those outputs before running them, then retain receipts/getters to verify the schema rather than assuming zero implies absence.

The ABI represents this small enum as `uint8` at the external boundary; naming the enum in an ad hoc Cast signature is unnecessary. The returned ordinal is meaningful only with the enum order from this contract's source.

## 3.2.5 — From records to accountable obligations

Lab Escrow needs an explicit Missing state because a mapping's default fields cannot represent an active zero-valued deposit safely. It also needs records retained after settlement so an indexer and operator can distinguish terminal history from absence. Creation events can enumerate IDs offchain; an increasing ID scheme can aid bounded lookup. Neither justifies looping over all history in each payment operation.

The eventual Python/SQLite indexer must preserve the amount domain. A uint256 value can exceed a signed 64-bit SQL integer; choosing an appropriate representation is part of end-to-end correctness. You do not need SQLite yet to see why a type choice crosses component boundaries.

## Checks and troubleshooting

Explain why an unwritten mapping returns a record-shaped default, why zero alone is ambiguous, and which assignment writes through to persistent state. Predict the result of calling versus sending `previewAndBump`. Explain why a getter does not enumerate mapping keys.

If a preview unexpectedly changed state, check whether you sent a transaction rather than simulated and which field uses `storage`. If a stored update disappeared, inspect receipt success and whether you changed only memory. If an enum output looks numeric, interpret it using the declaration's order. If a copy causes a compiler error, check the data location and whether the type can exist there.

The [Solidity 0.8.30 types and data-location documentation](https://docs.soliditylang.org/en/v0.8.30/types.html) is the authoritative lookup for assignment semantics. Read the subsection for the relevant location/type rather than importing a Python aliasing rule. Source checked 2026-11-27.

**Next:** [Exercise 3.2](exercises/lesson02/lesson02.md), then [Callers and errors](lesson03-callers-and-errors.md).
