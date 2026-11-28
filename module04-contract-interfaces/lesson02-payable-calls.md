# Lesson 4.2 — Receive ETH, yield control and preserve a claim on failure

**Module:** [04 — Contract Interfaces](README.md)\
**Prerequisites:** Lessons 3.2–3.3 and 4.1: mappings, caller/value, error rollback, deployment and logs. No callback test library is needed; all demonstration contracts appear below.

## Outcomes

Predict which entry receives a call, trace low-level call success/failure and callback execution, distinguish assets from obligations, and verify that a rejecting recipient does not erase an authorized claim.

## 4.2.1 — Payable permits value; it does not define accounting

A function marked `payable` can accept positive `msg.value`. It can still accept zero unless it checks otherwise. A plain nonpayable function rejects attached positive value before its body proceeds. A direct ETH transfer has empty calldata; Solidity dispatches it to `receive()` if present, otherwise to `fallback()` if suitable. Unknown nonempty calldata reaches `fallback()`. The fallback must be payable to receive positive value. Neither handler is automatically a deposit policy.

The **contract balance** is native ETH at the address. A **liability** or obligation is an amount the program recognizes as owed to someone. The balance may include surplus due to protocol paths or test adjustments that do not call the deposit function. Conversely, a bug can promise more than it holds. Such an unsolicited increase is often called forced ETH: it does not execute your ordinary deposit-accounting path. In local tests Anvil can also change a balance administratively; that is test setup, not proof of a legitimate payment. Keep both concepts explicit; “the transfer succeeded” does not establish who was credited.

A contract recipient is executable code. Sending ETH through a call can invoke its receive/fallback code synchronously, before the sender resumes. A **callback** occurs when that recipient calls back into the sender or another component during that nested execution. It is not a second transaction racing in parallel.

## 4.2.2 — A single-claim demonstration, not the exercise ledger

Create `payment-demo` with the standard configuration and `src/PaymentDemo.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;

contract OneClaimDemo {
    error Unauthorized();
    error Empty();
    error PayoutFailed();
    address public immutable owner;
    uint256 public owed;

    constructor(address initialOwner) {
        owner = initialOwner;
    }

    function fund() external payable {
        if (msg.sender != owner) revert Unauthorized();
        if (msg.value == 0) revert Empty();
        owed += msg.value;
    }

    function take(address payable recipient) external {
        if (msg.sender != owner) revert Unauthorized();
        uint256 amount = owed;
        if (amount == 0 || recipient == address(0)) revert Empty();
        owed = 0;
        (bool ok, ) = recipient.call{value: amount}("");
        if (!ok) revert PayoutFailed();
    }
}

contract ReceiptDemo {
    uint256 public calls;
    event Accepted(uint256 amount);
    receive() external payable {
        calls += 1;
        emit Accepted(msg.value);
    }
}

contract RejectDemo {
    receive() external payable {
        revert("no ETH here");
    }
}

contract DispatchDemo {
    event Route(uint256 route, uint256 amount);
    receive() external payable { emit Route(1, msg.value); }
    fallback() external payable { emit Route(2, msg.value); }
}
```

The ledger deliberately has only one configured owner/claim. The independent exercise generalizes to per-caller credits and a different interface; do not submit this example as its implementation. No production security claim is made for this fixture.

`address payable` expresses the intended ETH recipient type. `recipient.call{value: amount}("")` performs a low-level call carrying the amount and empty bytes. It returns a Boolean and return-data bytes; the omitted second binding means we do not use the return data. Low-level failure returns false rather than automatically reverting the caller. The following `if (!ok)` deliberately turns failure into an outer revert.

`||` means logical OR. `owed = 0` is an accounting effect applied before yielding control. During a recipient's callback, the spent claim is already absent. This checks/effects/interactions order reduces a reentrancy risk but does not replace review of every callback-reachable entry point. Module 06 supplies a full threat model and adversarial tests.

## 4.2.3 — Observe dispatch and payment

Build once, deploy each type using `forge create --broadcast --unlocked` as taught, and set `CLAIM`, `RECEIVER`, `REJECTOR` and `DISPATCH` to their actual addresses. OneClaimDemo needs `--constructor-args "$ALICE"`; the other three have no constructor arguments.

```bash
cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked --value 3wei "$DISPATCH"
cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked --value 4wei \
  --data 0x12345678 "$DISPATCH"
cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked --value 11wei \
  "$CLAIM" 'fund()'
cast call --rpc-url "$RPC_URL" "$CLAIM" 'owed()(uint256)'
cast balance --rpc-url "$RPC_URL" "$CLAIM"
cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked \
  "$CLAIM" 'take(address)' "$RECEIVER"
cast call --rpc-url "$RPC_URL" "$CLAIM" 'owed()(uint256)'
cast call --rpc-url "$RPC_URL" "$RECEIVER" 'calls()(uint256)'
```

The first receipt's Route event reports route 1, amount 3; the nonempty unknown selector takes route 2, amount 4. In the funded claim, owed and balance both start at 11. Successful payout leaves owed zero, increments the receiver's count and emits Accepted(11). Inspect the receiver's balance too. `calls` demonstrates that code executed as part of payment; a recipient is not an inert bank-account slot.

The low-level call is not equivalent to a wallet-to-wallet transfer that universally costs 21,000 gas. Its code can run additional work, reject or call elsewhere. Record the actual receipt's gas rather than assuming a constant budget from plain transfers.

## 4.2.4 — Reject, roll back, then recover

Fund the claim again with 13 wei. A simulation of `take(REJECTOR)` should fail and leave owed unchanged. To observe included rollback locally, submit with an explicit adequate gas ceiling:

```bash
cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked --value 13wei \
  "$CLAIM" 'fund()'
cast call --rpc-url "$RPC_URL" --from "$ALICE" "$CLAIM" 'take(address)' "$REJECTOR"
```

Retain the expected simulation error; then run separately:

```bash
BAD_TX=$(cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked --async \
  --gas-limit 200000 "$CLAIM" 'take(address)' "$REJECTOR")
cast receipt --rpc-url "$RPC_URL" --async "$BAD_TX"
cast call --rpc-url "$RPC_URL" "$CLAIM" 'owed()(uint256)'
cast balance --rpc-url "$RPC_URL" "$CLAIM"
cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked \
  "$CLAIM" 'take(address)' "$BOB"
```

On the stated Anvil configuration, the bad transaction is included with status 0. The recipient rejects, low-level `ok` is false, and the outer revert restores the earlier owed value 13 and retained balance 13. Alice pays the failed execution fee and consumes a nonce, but her claim is not erased. The later successful payout to Bob can consume it.

Compare a hypothetical implementation that ignores false. It could finish successfully after setting owed to zero even though no ETH left, erasing the user's claim. Revert semantics are not the flaw; failure-handling policy is. A parent that intentionally catches a subcall failure can preserve its own unrelated changes, so the whole transaction need not revert merely because any inner call failed.

## 4.2.5 — Failure isolation and batch hazards

A push loop that pays many recipients in one transaction may let one rejecting recipient block everyone. A per-user **pull withdrawal** lets the entitled user choose when and where to receive payment; a rejected withdrawal affects that attempt rather than unrelated users' progress. The bookkeeping still needs correct authority, effects, reentrancy protection and accounting. Pull payment is a useful decomposition, not automatic security.

If unsolicited ETH increases balance, it must not automatically grant someone an equal claim. If accounting liabilities exceed available assets, the system is insolvent even when individual calls look plausible. Later invariants relate totals to per-user credits; here learn to ask which state each observation actually proves.

A partial-withdrawal variant needs an additional input rule: require `0 < amount <= credit`, subtract only that amount before interacting, and preserve the remainder. A failed call must restore the original credit through rollback. The rule generalizes the full-claim example without changing whose authority controls the withdrawal.

## Checks and troubleshooting

Predict receive/fallback dispatch for empty versus unknown nonempty input. Explain why ignoring low-level false can lose a claim. Draw the nested order: clear owed → recipient receive → return/failure → caller decision. Explain which effects survive each failure boundary.

If the rejecting fixture appears to succeed, verify its deployed address/code and that you inspected the correct receipt. If Cast refuses to send during estimation, that is earlier failure; use the explicit local gas demonstration only for the controlled lab. If a sender's own ETH balance changes, account for fees before comparing principal. If a callback modifies a getter, do not mistake it for a separately mined transaction.

References checked 2026-11-27: [Solidity receive/fallback](https://docs.soliditylang.org/en/v0.8.30/contracts.html#receive-ether-function), [address calls](https://docs.soliditylang.org/en/v0.8.30/types.html#members-of-address-types), [security considerations](https://docs.soliditylang.org/en/v0.8.30/security-considerations.html). Read these as versioned language behavior, not an audit of your implementation.

**Next:** [Exercise 4.2](exercises/lesson02/lesson02.md), then [State machines](lesson03-state-machines.md).
