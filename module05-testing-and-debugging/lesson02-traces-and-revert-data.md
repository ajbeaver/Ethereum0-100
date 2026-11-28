# Lesson 5.2 — Trace the failure to the frame that caused it

**Module:** [05 — Testing and debugging](README.md)

**Prerequisites:** [5.1](lesson01-unit-tests.md), ABI selectors from Module 02, and Module 04's external-call and rollback model. Reuse only the disposable testing-demo project, not an exercise submission.

## 5.2.1 — Errors travel through call frames

A **call frame** is one invocation's execution context: target, caller, input, value, available gas and return/revert data. A contract calling another contract adds a nested frame. The inner frame can fail while the outer frame catches that failure, translates it, or propagates it. A final receipt's status answers whether overall execution succeeded; it does not identify every nested failure or explain why a contract chose its result.

Solidity custom-error bytes begin with a four-byte selector followed by ABI-encoded arguments. `Error(string)` is the conventional string-error form. `Panic(uint256)` describes compiler-generated checked-runtime failures such as arithmetic underflow; panic code `0x11` identifies checked arithmetic overflow/underflow. Empty bytes mean no encoded explanation. None of these forms authenticate the callee: malicious code can fabricate familiar error bytes. Diagnose using the known code and call tree together.

A trace is evidence about execution in a specified test/state. It is not a source-code proof or a report that the operation was finalized on mainnet. Replay-based node traces also depend on the endpoint retaining the needed state and supporting that nonstandard/debug interface; our first investigation uses Forge locally.

## 5.2.2 — Complete worked failure with translation

Add `src/DispatchDemo.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;
contract RejectDemo {
    error NoThanks();
    receive() external payable { revert NoThanks(); }
}
contract DispatchDemo {
    error DeliveryFailed();
    uint256 public delivered;
    function send(address payable recipient) external payable {
        delivered += msg.value;
        (bool ok,) = recipient.call{value: msg.value}("");
        if (!ok) revert DeliveryFailed();
    }
}
```

The sender updates before interaction, but propagates failure as its own custom error. This contract demonstrates rollback; it is not a full withdrawal protocol. Its `delivered` update also rolls back when the outer call reverts.

Add `test/DispatchDemo.t.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;
import {Test} from "forge-std/Test.sol";
import {DispatchDemo, RejectDemo} from "../src/DispatchDemo.sol";
contract DispatchDemoTest is Test {
    function testTranslatedFailureRollsBack() public {
        DispatchDemo sender = new DispatchDemo();
        RejectDemo recipient = new RejectDemo();
        vm.deal(address(this), 1 ether);
        vm.expectRevert(DispatchDemo.DeliveryFailed.selector);
        sender.send{value: 13 wei}(payable(address(recipient)));
        assertEq(sender.delivered(), 0);
        assertEq(address(recipient).balance, 0);
        assertEq(address(sender).balance, 0);
    }
    receive() external payable {}
}
```

Run only this test with full successful-test traces:

```bash
forge test --match-test testTranslatedFailureRollsBack -vvvv
cast sig 'DeliveryFailed()'
cast sig 'NoThanks()'
```

The first command should pass: expecting rejection is part of the desired behavior. The two Cast commands compute selectors without contacting a node. Compare them to the trace; neither is an inclusion or transaction identifier.

The relevant call-tree shape is:

```text
DispatchDemoTest
  DispatchDemo.send(recipient), value 13
    RejectDemo.receive(), value 13
      revert NoThanks()
    revert DeliveryFailed()
  assertions observe delivered=0, recipient=0, sender=0
```

Trace formatting and addresses vary. The decisive observations are that the recipient frame is reached, it fails, and the outer frame translates the failure. The external caller sees `DeliveryFailed`, not necessarily the recipient's bytes. Checking only the outer selector cannot tell whether delivery reached the recipient; the call tree can.

## 5.2.3 — Debug from the first divergent expectation

Start with a concrete requirement and the smallest failing input. Ask which frame first violates it. In the example, a low-level `call` returns `ok=false`; it does not automatically throw. The sender then explicitly reverts. If the sender ignored `ok`, its state could commit despite failed delivery. If it bubbled the returned bytes, the outer user might see the recipient's `NoThanks` instead. These are different interface policies.

For a failing test, use `forge test --match-test NAME -vvvv` rather than scanning hundreds of traces. Record the contract source, tool/dependency revisions, test name, relevant arguments and the short path to the failing frame. Interpret `msg.sender` at each level rather than assigning the transaction's original sender to all frames. Exclude irrelevant setup noise when writing the annotated trace, but retain the original command/output separately.

Do not fix a test by loosening its assertion until it turns green. First decide whether the implementation or the expectation violates the written requirement. A wrong-time path and a wrong-caller path should be separately arranged so the test reaches its intended guard. If a caller is unauthorized and the deadline also passed, observing rejection alone cannot establish which guard was exercised.

## 5.2.4 — Failure recovery is an integration property

For a credit withdrawal, an initial failed payout must preserve the owner's claim, and a later authorized payout to a willing recipient must still work. That requires more than proving one revert. The failure path should not leave a lock set or consume credit permanently. Build a fixture with known credit, a rejecting receiver and an ordinary recipient, then check each operation's expected state. Module 04 teaches that credit belongs to the caller while the payout destination may differ.

Test doubles model one behavior deliberately. A rejecting receiver isolates payout failure; a reentering receiver isolates callback hazards. A happy-path EOA alone cannot expose either. A trace that reaches the wrong deployed address may instead reveal a bad fixture, stale variable or wrong project artifact. Resolve identity before diagnosing EVM behavior.

## 5.2.5 — Troubleshooting, evidence limits and review

If no inner frame appears, the call may have failed an earlier guard, or the test may have used the wrong recipient. If the expected selector differs, compare canonical error name/types, argument encoding and the actual outer translation. A panic is not an authorization error. Empty revert bytes are not evidence that nothing happened before rollback. A test can pass while the wrong path is exercised if its expectation is broad.

Attach a minimal reproduction and annotated frame path when filing a local issue or preparing an upstream report. It helps maintainers distinguish an interface-policy disagreement from a runtime bug. The [Solidity error-handling reference](https://docs.soliditylang.org/en/v0.8.30/control-structures.html#error-handling-assert-require-revert-and-exceptions) explains failure forms; [Forge verbosity](https://getfoundry.sh/forge/tests/traces/) explains local trace displays. These are established development tools, not consensus finality signals.

## Knowledge checks

1. Which error does the outer caller observe when a callee's failure is translated? Which evidence locates the original frame? (§5.2.1–2)
2. Why can a passing expected-revert test still fail to test authorization? (§5.2.3)
3. What state should be checked after failed delivery and after a later successful withdrawal? (§5.2.4)
4. Why is a selector a decoding clue rather than an authentication mechanism? (§5.2.1)

Complete the [exercise](exercises/lesson02/lesson02.md), then [fuzzing and invariants](lesson03-fuzzing-and-invariants.md).
