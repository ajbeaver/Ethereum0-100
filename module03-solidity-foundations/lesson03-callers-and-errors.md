# Lesson 3.3 — Enforce authority at the current call boundary

**Module:** [03 — Solidity Foundations](README.md)\
**Prerequisites:** Lessons 3.1–3.2 and Module 02 simulation/ABI methods. Set distinct local Alice/Bob accounts. No authentication framework or factory knowledge is assumed.

## Outcomes

Trace `msg.sender` and `msg.value` through ordinary calls, encode an explicit operator policy, distinguish checks from diagnostic errors, and verify both allowed progress and rejected calls without assuming a terminal error proves a mined failure.

## 3.3.1 — The current call is the unit of context

An externally initiated transaction can invoke several contracts. Each ordinary external call creates a **call frame**, an execution context with its own caller, input and attached value. `msg.sender` identifies the immediate caller of that frame. `msg.value` is the wei attached to that frame, not all ETH the original wallet owns or all ETH held by the target.

For `Alice → Relay → Gate`, Gate sees Relay as `msg.sender`, while Relay sees Alice. `tx.origin` identifies the original transaction sender, but does not establish that this sender authorized every downstream action. Using it as a replacement for immediate-caller authorization can grant unintended authority through a malicious relay. Module 06 explores that attack.

A contract wallet is a legitimate code-bearing caller. Do not equate “has code” with “must be an attacker,” or assume every valid actor is a plain EOA. Define the supported role and verification boundary rather than classifying callers by a code-size heuristic. Production EOA delegation further weakens simplistic account classifications; the local fixture remains plain accounts plus conventional contracts.

## 3.3.2 — A complete authorized demonstration

Create a separate `gate-demo` project with the standard Foundry configuration. Write `src/GateDemo.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;

contract GateDemo {
    error InvalidOperator();
    error Unauthorized(address caller);
    error WrongPayment(uint256 supplied);

    address public immutable operator;
    uint256 public version;
    uint256 public paid;

    constructor(address initialOperator) {
        if (initialOperator == address(0)) revert InvalidOperator();
        operator = initialOperator;
    }

    function advance() external {
        if (msg.sender != operator) revert Unauthorized(msg.sender);
        version += 1;
    }

    function paidAdvance() external payable {
        if (msg.sender != operator) revert Unauthorized(msg.sender);
        if (msg.value != 5 wei) revert WrongPayment(msg.value);
        version += 1;
        paid += msg.value;
    }
}

interface IAdvancer {
    function advance() external;
}

contract ForwarderDemo {
    function forward(address target) external {
        IAdvancer(target).advance();
    }
}
```

`immutable` assigns an authority at construction and prevents later ordinary reassignment; its value can affect deployed runtime bytes. `address(0)` is the zero address and is rejected because an accidentally absent operator would break the intended workflow. `!=` means not equal. The predicate checks permission; `revert Unauthorized(msg.sender)` communicates rejection. Custom error arguments encode useful diagnostics but do not enforce anything by their names alone.

`payable` permits positive call value. It does not require positive value: `paidAdvance` separately requires exactly five wei. `paid` records this example's accepted payments, not each participant's claim; no withdrawal mechanism is provided. Never fund this teaching fixture on a public network.

An **interface** declaration describes methods without implementing them. `IAdvancer(target)` treats an address as that interface for type-checked encoding; it does not verify that the target is honest or implements it. The forwarder makes an ordinary call, not a special signature delegation. It forwards no ETH here. The amount that a relay receives and the amount it forwards are separate choices.

## 3.3.3 — Deploy, simulate rejection and commit permitted progress

Build and deploy GateDemo using Lesson 3.1's method with Alice as constructor input:

```bash
forge build
forge create --rpc-url "$RPC_URL" --from "$ALICE" --unlocked --broadcast \
  src/GateDemo.sol:GateDemo --constructor-args "$ALICE"
```

Set `GATE` to the returned address. Then:

```bash
cast call --rpc-url "$RPC_URL" "$GATE" 'operator()(address)'
cast call --rpc-url "$RPC_URL" "$GATE" 'version()(uint256)'
cast call --rpc-url "$RPC_URL" --from "$BOB" "$GATE" 'advance()'
cast call --rpc-url "$RPC_URL" "$GATE" 'version()(uint256)'
cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked "$GATE" 'advance()'
cast call --rpc-url "$RPC_URL" "$GATE" 'version()(uint256)'
cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked --value 5wei \
  "$GATE" 'paidAdvance()'
cast call --rpc-url "$RPC_URL" "$GATE" 'paid()(uint256)'
```

Expect operator Alice, initial version 0, a simulation error for Bob, unchanged version 0, then a successful authorized transaction and version 1. The paid transaction advances version again and records 5 paid wei. Save the actual error bytes/message and decode against the known ABI rather than assuming every provider prints a name.

Custom errors have a four-byte selector derived from their canonical signature followed by ABI arguments. For example `cast sig 'Unauthorized(address)'` identifies the expected selector. Error data is diagnostic content returned by a callee, not an authentication token. A malicious contract can imitate an error signature too.

## 3.3.4 — Prove the relay distinction

Deploy ForwarderDemo from the same file, setting `FORWARDER` to its address. Simulate Alice calling it:

```bash
forge create --rpc-url "$RPC_URL" --from "$ALICE" --unlocked --broadcast \
  src/GateDemo.sol:ForwarderDemo
cast call --rpc-url "$RPC_URL" --from "$ALICE" \
  "$FORWARDER" 'forward(address)' "$GATE"
```

The inner call to Gate rejects because the forwarder is the immediate caller, even though Alice initiated the outer call. The failure propagates through this ordinary typed call. This is not evidence that contract wallets cannot be operators: if the intended policy made the forwarder the operator, the same caller relationship would satisfy it. Authority is a configured relationship, not a privileged property of Alice's name.

A constructor that assigns `operator = msg.sender` behaves differently if a **factory**, another contract creating instances, deploys it. The constructor then sees that factory as immediate creator. Passing an explicit operator argument avoids accidental factory ownership. A later test can compare direct deployment with factory deployment using the `new Contract(arguments)` creation syntax once testing/fixtures are introduced.

## 3.3.5 — Rollback and failure stages

When the top-level execution reverts, contract writes, internal ETH movements and logs from that reverted execution do not persist. Included failed execution still consumes a sender nonce and pays gas. A rejected simulation creates no mined receipt and consumes neither. A send may fail before broadcast during gas estimation, so a CLI error alone does not establish included failure.

Even if code writes before a later failing check, reverting the call undoes those writes. This does not make write-before-check a good pattern: nested calls can observe intermediate state before the revert decision, as Modules 04–06 teach. Design checks before effects and understand external-call boundaries.

An inner call's failure can be handled by an outer caller using low-level calls or explicit catching; it need not always revert the whole transaction. Here the ordinary typed forwarder call propagates failure. The next module demonstrates Boolean-returning low-level calls and rollback decisions before asking you to implement recipient fixtures.

## Checks, troubleshooting and ecosystem connection

Predict caller and value at each arrow of a relay path. Explain why `payable` and “exactly five wei” are distinct conditions. Explain what the error declaration contributes beyond the permission predicate. Propose evidence distinguishing a simulated rejection from an included status-0 transaction.

If an authorized call fails, inspect `operator()`, the actual `--from`, the selected chain/address and attached value. If a getter seems unchanged after a successful simulation, that is expected. If a send fails during estimation, use simulation/error evidence and do not invent a receipt. If a relay unexpectedly succeeds, verify which instance/operator you deployed before assuming the caller rule changed.

Use [Solidity function/error documentation](https://docs.soliditylang.org/en/v0.8.30/contracts.html#functions) and [execution-context globals](https://docs.soliditylang.org/en/v0.8.30/units-and-global-variables.html#block-and-transaction-properties). For a bounded lookup, read `msg.sender`, `msg.value`, error and call sections; no full language reference is required. Sources checked 2026-11-27.

**Next:** [Exercise 3.3](exercises/lesson03/lesson03.md), [assessment](assessment.md), then [Contract Interfaces](../module04-contract-interfaces/README.md).
