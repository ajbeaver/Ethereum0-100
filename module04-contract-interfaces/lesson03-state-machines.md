# Lesson 4.3 — Specify state, authority and deadline transitions

**Module:** [04 — Contract Interfaces](README.md)\
**Prerequisites:** Modules 01–03, event interfaces and callback/rollback from 4.1–4.2. Use a fresh local node; no production timestamp manipulation or time service is assumed.

## Outcomes

Translate a transition table into guards/effects, separate existence/state/role/time checks, partition deadline boundaries, and use explicit local block controls to reproduce edge cases without confusing a clock change with a committed action.

## 4.3.1 — Give the state machine a contract

A **state machine** defines allowed states and transitions. A **precondition** says when an action is permitted. A **postcondition** says what must be true after success. A role check and a state check answer different questions: an active record can reject an unauthorized caller, and the correct caller can be rejected after settlement.

Lab Escrow's intended transitions are:

| Current state | Action | Required conditions | Next state / obligation |
|---|---|---|---|
| Missing | open | positive amount, valid distinct parties, future deadline | Active; principal recorded |
| Active | release | payer, timestamp before deadline | Released; principal becomes payee credit |
| Active | refund | payer, timestamp at/after deadline | Refunded; principal becomes payer credit |
| Released / Refunded | settle again | never permitted | reject without a second credit |

This table specifies behavior before choosing Solidity storage layout. Terminal records remain queryable; they are not erased into Missing. The deadline does not schedule automatic execution: a user must submit a transaction, and the guard evaluates its actual execution context.

## 4.3.2 — Partition time without gaps or overlaps

For deadline 2,000, strict release `< deadline` and inclusive refund `>= deadline` give one permitted time branch:

| Timestamp | Release time predicate | Refund time predicate |
|---|---|---|
| 1,999 | true | false |
| 2,000 | false | true |
| 2,001 | false | true |

Using `<=` for release and `>=` for refund makes both time predicates true at the boundary. This does not mean both terminal actions can succeed if state guards are correct; it means execution order chooses which competing valid transition wins at the boundary. A precise policy should avoid accidentally leaving that decision to ordering. Using `<` and `>` instead would leave a gap at exact equality.

`block.timestamp` is Unix seconds from the executing block. Treat it as an execution input suitable for broad deadlines, not a secret random value or exact wall-clock scheduler. A simulation may occur before the deadline and inclusion afterward. The signature does not freeze the timestamp used by the contract.

## 4.3.3 — A small complete timed demonstration

Create `window-demo` with standard configuration and `src/WindowDemo.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;

contract WindowDemo {
    enum Phase { Ready, Finished, Expired }
    error WrongActor();
    error Terminal();
    error WrongTime();
    address public immutable actor;
    uint256 public immutable deadline;
    Phase public phase;
    event Changed(Phase phase);

    constructor(address initialActor, uint256 closeAt) {
        if (initialActor == address(0)) revert WrongActor();
        if (closeAt <= block.timestamp) revert WrongTime();
        actor = initialActor;
        deadline = closeAt;
    }

    function finish() external {
        if (msg.sender != actor) revert WrongActor();
        if (phase != Phase.Ready) revert Terminal();
        if (block.timestamp >= deadline) revert WrongTime();
        phase = Phase.Finished;
        emit Changed(phase);
    }

    function expire() external {
        if (msg.sender != actor) revert WrongActor();
        if (phase != Phase.Ready) revert Terminal();
        if (block.timestamp < deadline) revert WrongTime();
        phase = Phase.Expired;
        emit Changed(phase);
    }
}
```

This demo has one window and one actor, not a mapping of escrow deposits or money. The exercise independently combines prior records with time/authority. `phase` defaults to ordinal zero, Ready. Every transition separately checks actor, current phase and time; then changes state and emits a matching event. The guard ordering can affect which diagnostic error appears when several conditions fail, but all prohibited cases must leave state unchanged.

## 4.3.4 — Control Anvil time deliberately

Start fresh and build. Read the latest block timestamp, choose a deadline safely in its future, and deploy:

```bash
NOW=$(cast block --rpc-url "$RPC_URL" latest --field timestamp)
DEADLINE=$((NOW + 3600))
forge create --rpc-url "$RPC_URL" --from "$ALICE" --unlocked --broadcast \
  src/WindowDemo.sol:WindowDemo --constructor-args "$ALICE" "$DEADLINE"
```

Set `WINDOW` to the deployed address. `$((...))` is shell integer arithmetic. Choosing 3,600 seconds creates enough room for the local experiment; it is not a universal deadline policy.

Before sending the first transition, run `cast rpc --rpc-url "$RPC_URL" evm_snapshot`. Copy its returned identifier without JSON quotes into `SNAPSHOT`. Retain that identifier with the Ready-state getters so the next section can restore the same initial state.

Anvil's `evm_setNextBlockTimestamp` configures the next mined block, not the current block and not a background function call:

```bash
BEFORE_DEADLINE=$((DEADLINE - 1))
cast rpc --rpc-url "$RPC_URL" evm_setNextBlockTimestamp "$BEFORE_DEADLINE"
FINISH_TX=$(cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked \
  --async "$WINDOW" 'finish()')
cast receipt --rpc-url "$RPC_URL" "$FINISH_TX"
FINISH_HEIGHT=$(cast receipt --rpc-url "$RPC_URL" "$FINISH_TX" blockNumber)
cast block --rpc-url "$RPC_URL" "$FINISH_HEIGHT" --field timestamp
cast call --rpc-url "$RPC_URL" "$WINDOW" 'phase()(uint8)'
```

Expect the executing timestamp to equal deadline minus one and phase to become 1. A second finish should reject due to terminal state. If another operation mines before the intended send, it may consume the configured next timestamp; inspect the actual receipt block rather than assuming the control applied to your transaction.

## 4.3.5 — Test equality from a clean retained state

Use the snapshot saved before finish in §4.3.4. `evm_snapshot` returns a local identifier, not a block hash or a durable backup. If you did not save one, deploy a new window before comparing branches; snapshotting an already terminal record cannot restore Ready.

After exploring one branch, restore the saved state with `cast rpc --rpc-url "$RPC_URL" evm_revert "$SNAPSHOT"`. Expect `true`; check it before interpreting later observations. Reverting invalidates newer history and may consume the snapshot identifier, so take a new snapshot if you need another branch. These are Anvil administrative methods, not public Ethereum transactions.

At the restored Ready state, take another snapshot, recording it as `EQUALITY_SNAPSHOT`, before configuring equality and explicitly mining an empty block:

```bash
cast rpc --rpc-url "$RPC_URL" evm_setNextBlockTimestamp "$DEADLINE"
cast rpc --rpc-url "$RPC_URL" evm_mine
cast block --rpc-url "$RPC_URL" latest --field timestamp
cast call --rpc-url "$RPC_URL" --from "$ALICE" "$WINDOW" 'finish()'
```

Expect the configured timestamp, then a finish simulation error at equality. The empty block changes time context but leaves phase Ready: contracts do not run by themselves. You can simulate `expire()` successfully at that state, then send it and verify the final phase/event. A later automined transaction may advance timestamp beyond equality, still satisfying expiry. To prove an exact included equality case, restore the Ready state saved in `EQUALITY_SNAPSHOT`, then submit the alternative branch:

```bash
cast rpc --rpc-url "$RPC_URL" evm_revert "$EQUALITY_SNAPSHOT"
cast rpc --rpc-url "$RPC_URL" evm_setNextBlockTimestamp "$DEADLINE"
EXPIRE_TX=$(cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked \
  --async --gas-limit 200000 "$WINDOW" 'expire()')
cast receipt --rpc-url "$RPC_URL" "$EXPIRE_TX"
EXPIRE_HEIGHT=$(cast receipt --rpc-url "$RPC_URL" "$EXPIRE_TX" blockNumber)
cast block --rpc-url "$RPC_URL" "$EXPIRE_HEIGHT" --field timestamp
cast call --rpc-url "$RPC_URL" "$WINDOW" 'phase()(uint8)'
```

Expect a true restore result, successful expiry at exactly DEADLINE and phase 2. Bypassing estimation is appropriate only for this deliberate local timing experiment.

## 4.3.6 — Turn the table into evidence

For each action, cover a success, wrong actor, wrong state and deadline edge. Confirm resulting getters/events; a function can return while applying the wrong amount or assigning the wrong participant. For rejection, show unchanged state and identify whether the evidence is a simulated error or mined failure. Preserve the initial state for each comparison rather than trying to release an already-refunded record and calling that a time test.

The independent `TimedRecord` is nonpayable and stores numeric principal. Its payer comes from the opener, its payee is an explicit distinct argument, IDs increase only on successful creation, and Missing is ordinal zero. It has no credits or ETH payout yet. This isolates transition reasoning before capstone accounting.

Ordering matters: once a valid settlement changes Active to a terminal state, a later settlement must reject. External callbacks must not observe half-applied state. Later security and indexing lessons use these same pre/postconditions to prevent duplicate credits and reconstruct ordered effects.

## Checks and troubleshooting

Explain why Active alone grants no authority, why equality belongs to exactly one policy branch, and why mining time does not execute a refund. Explain why using the same terminal instance for every time test invalidates the comparison.

For timestamp errors, choose a future time relative to the node's current head; nodes generally reject backward time. For an unexpected equality result, inspect the actual execution block, snapshot restoration and estimation context. Never use Anvil time-control methods against a production RPC. Consult the [Anvil reference](https://getfoundry.sh/anvil/reference/) and [Solidity timestamp globals](https://docs.soliditylang.org/en/v0.8.30/units-and-global-variables.html#block-and-transaction-properties); checked 2026-11-27.

**Next:** [Exercise 4.3](exercises/lesson03/lesson03.md), [assessment](assessment.md), then [Testing and Debugging](../module05-testing-and-debugging/README.md).
