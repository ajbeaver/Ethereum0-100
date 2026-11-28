# Lesson 6.1 — Trace a callback before defending against it

**Module:** [06 — Smart-contract security](README.md)

**Prerequisites:** Modules 04–05: low-level ETH calls, nested frames, rollback, test actors, traces and independent state assertions. Use a separate local Forge project configured as in Lesson 5.1; do not deploy vulnerable examples publicly.

## 6.1.1 — Begin with the security claim

A **threat model** identifies assets, trusted parties, attacker capabilities and properties to preserve. A withdrawal system holds assets on behalf of people with recorded claims. An attacker can call exposed functions, choose inputs and supply a recipient contract whose code runs during payment. They need not control validators or break signatures to exploit a state-ordering mistake.

The core claim is that one entitlement cannot produce two payments and one user's action cannot consume another user's assets. **Reentrancy** occurs when external execution calls back into a component before the original invocation finishes. Transactions need not execute simultaneously: nested calls within a single transaction are enough. A recipient is executable code, not merely a passive address.

A security test needs more than a malicious-looking call. Establish attacker authority, available assets and observable harm. A vault containing only the attacker's own deposit may lack funds for a duplicate payment, hiding the defect. A second honest depositor makes the loss observable. Keep attack code local and deliberately bounded so the failure is reproducible.

## 6.1.2 — A worked single-refund attack

The following different teaching problem has one recorded refund claimant. It illustrates callback timing; your independent exercise will build a multi-user credit ledger. Create `src/RefundDemo.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;
contract RefundDemo {
    address payable public claimant;
    uint256 public amount;
    constructor(address payable claimant_, uint256 amount_) payable {
        claimant = claimant_; amount = amount_;
    }
    function claim() external {
        require(msg.sender == claimant, "claimant");
        uint256 due = amount;
        require(due != 0, "empty");
        (bool ok,) = claimant.call{value: due}("");
        require(ok, "delivery");
        amount = 0;
    }
}
interface IRefund { function claim() external; }
contract RefundReceiver {
    IRefund public target;
    bool public entered;
    function setTarget(IRefund target_) external { target = target_; }
    function begin() external { target.claim(); }
    receive() external payable {
        if (!entered) {
            entered = true;
            (bool ok,) = address(target).call(abi.encodeCall(IRefund.claim, ()));
            // Deliberately allow the original delivery to finish if the callback fails.
            if (!ok) return;
        }
    }
}
```

The receiver attempts one callback, not an unbounded recursive attack. Its `entered` flag is test-fixture control, not a protection in the vulnerable target. The low-level nested call lets the receiver swallow a nested rejection so a later fixed target can still complete the legitimate original payment.

Add `test/RefundDemo.t.sol` using Lesson 5.1's pinned test library:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;
import {Test} from "forge-std/Test.sol";
import {RefundDemo, RefundReceiver, IRefund} from "../src/RefundDemo.sol";
contract RefundDemoTest is Test {
    function testCallbackDuplicatesRefund() public {
        vm.deal(address(this), 20 wei);
        RefundReceiver receiver = new RefundReceiver();
        RefundDemo target = new RefundDemo{value: 20 wei}(payable(address(receiver)), 6 wei);
        receiver.setTarget(IRefund(address(target)));
        receiver.begin();
        assertEq(address(receiver).balance, 12 wei);
        assertEq(address(target).balance, 8 wei);
        assertEq(target.amount(), 0);
    }
}
```

Run `forge test --match-test testCallbackDuplicatesRefund -vvvv`. It should pass because the demonstration asserts the vulnerable result, not because the system is safe. The trace contains outer `claim`, the receiver's first `receive`, nested `claim`, a second `receive`, then returns. The caller check passes on both claims because the same entitled recipient calls back.

| Moment | Recorded claim | Receiver gain | Why |
|---|---:|---:|---|
| Before outer claim | 6 | 0 | Refund entitlement exists |
| First payment enters receiver | 6 | 6 | Target has not consumed claim |
| Nested claim reads amount | 6 | 6 | Same entitlement appears available |
| Nested payment | 6 | 12 | Unrelated extra assets make it possible |
| Both frames finish | 0 | 12 | Clearing twice cannot undo duplicate payment |

Checking only final `amount==0` would miss the loss. Trace both assets and liabilities.

## 6.1.3 — Restore consistency before giving up control

**Checks-effects-interactions (CEI)** orders a transition: validate authority/state, update persistent accounting, then call untrusted code. For this refund, set `amount=0` before the external call. A nested claim then sees no entitlement. If delivery fails and the outer function reverts, rollback restores the claim. The local assignment asks you to implement the analogous rule in a different ledger, not copy a full fixed vault.

A **reentrancy guard** tracks entry and rejects protected nested calls. It is useful when several public functions share state, but cannot replace correct accounting. Consider both same-function and cross-function reentry: a guarded `withdraw` might call a recipient that enters an unguarded `release` observing half-updated aggregates. An internal helper called by two public wrappers must obey one coherent entry policy; independently guarding the wrong layer can accidentally reject legitimate calls or leave one wrapper unprotected.

A conventional guard has states “not entered” and “entered”; set entered before protected work, restore on normal exit, and rely on revert rollback on failure. Reusing a reviewed library is preferable to inventing a production guard, but understand the version and its assumptions. A guard prevents a class of nested transitions, not every malicious interaction or read of inconsistent state.

## 6.1.4 — Extend the review beyond the payment function

List every public/external entry that reads or modifies the same claims and totals. At each external call ask what invariants already hold, which callbacks are permitted, and what rollback restores. A read-only call can still observe temporarily inconsistent data; another component may use that answer in an unsafe decision. Do not assume `view` at the caller's interface makes a dependency truthful or harmless.

Pull-based settlement separates recognizing a credit from actually delivering ETH. Lab Escrow release/refund moves an active deposit to a credit without interacting with the recipient. Withdrawal performs interaction later, after consuming credit. This narrows the callback boundary and lets a rejecting recipient affect its own delivery rather than every depositor's progress.

Write tests for the legitimate payment as well as attempted theft. A “fix” that rejects all contract recipients can make the attack fail while breaking supported wallets. Assert one payment, unchanged honest user's credit, consistent totals, and recoverability after rejecting delivery. Expecting any revert without those checks can reward a broken vault.

## 6.1.5 — Misconceptions, troubleshooting and broader context

Reentrancy is not a second transaction racing in a mempool. It is not defeated by higher gas prices. It can occur through token receiver hooks as well as native ETH. Restricting all callers to presumed EOAs is not a modern wallet compatibility policy, especially with programmable accounts and delegation.

If the attack does not pay twice, inspect target balance, claimant identity, callback flag and whether the nested call actually reached the vulnerable function. If the entire test reverts, the receiver may be propagating nested failure instead of recording it. If the fixed test succeeds by making every payout fail, add the legitimate receiver case. A passing proof-of-concept test establishes the local defect and conditions, not exploitability of an unrelated deployed system.

Read the [Solidity reentrancy/security guidance for 0.8.30](https://docs.soliditylang.org/en/v0.8.30/security-considerations.html#reentrancy) for the general callback warning. Keep reproductions local and apply Lesson 6.3's disclosure procedure before handling real targets.

## Knowledge checks

Why does the caller check not stop this receiver? Which state is stale during its callback? Why are extra assets necessary to reveal the loss? What must remain true at every callback boundary even with a guard? Explain before opening the [exercise](exercises/lesson01/lesson01.md). Next: [authorization and griefing](lesson02-authorization-and-griefing.md).
