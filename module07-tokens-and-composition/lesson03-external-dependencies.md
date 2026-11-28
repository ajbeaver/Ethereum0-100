# Lesson 7.3 — State what you trust beyond your own code

**Module:** [07 — Tokens and composition](README.md)

**Prerequisites:** Lessons 7.1–7.2, credit accounting in 6.3 and Forge test doubles/traces. The capstone remains single-chain native ETH; this chapter teaches how to evaluate extensions rather than adding them silently.

## 7.3.1 — An interface is an agreement about shape

An ABI tells you how to encode a call and decode an expected result. It cannot guarantee honest balances, permanent behavior, availability or economic value. A dependency review names the exact address/network/code or upgrade mechanism, the property the caller needs, the party able to change it, and the failure response.

A **test double** is a local replacement designed to exhibit one behavior: success, false return, revert, missing data, reduced delivery, rebasing or callback. A **fee-taking token** delivers less than the requested amount. A **rebasing token** can change balances through a supply adjustment without an ordinary transfer involving the holder. Neither is automatically malicious, but a vault promising exact-transfer fixed-balance accounting must either support the behavior or reject it deliberately.

Suppose a caller requests 200 units, receives 190 and credits 200. It created 10 unfunded units of liability even though the transfer returned true. SafeERC20 addresses return conventions, not the amount delivered. A before/after balance delta can establish observed receipt under an honest balance API, but cannot prove future balance stability or trustworthy reporting.

## 7.3.2 — Observe reduced receipt locally

Create `src/FeeReceiptDemo.sol` in the pinned token-demo project:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;
contract FeeReceiptDemo {
    mapping(address => uint256) public balanceOf;
    constructor(address holder) { balanceOf[holder] = 1_000; }
    function transfer(address to, uint256 amount) external returns (bool) {
        require(amount >= 10, "minimum");
        balanceOf[msg.sender] -= amount;
        balanceOf[to] += amount - 10;
        return true;
    }
}
```

This intentionally incomplete teaching token burns a fixed 10-unit fee. It lacks allowances, standard events and other ERC-20 requirements and must not be presented as compliant. Its checked subtraction also rejects insufficient balance. A small test can compare requested amount with actual receipt:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;
import {Test} from "forge-std/Test.sol";
import {FeeReceiptDemo} from "../src/FeeReceiptDemo.sol";
contract FeeReceiptDemoTest is Test {
    function testRequestedIsNotReceived() public {
        address sender = address(0xA11CE);
        address recipient = address(0xB0B);
        FeeReceiptDemo token = new FeeReceiptDemo(sender);
        uint256 beforeBalance = token.balanceOf(recipient);
        vm.prank(sender);
        assertTrue(token.transfer(recipient, 200));
        uint256 received = token.balanceOf(recipient) - beforeBalance;
        assertEq(received, 190);
        assertLt(received, 200);
    }
}
```

Save as `test/FeeReceiptDemo.t.sol`; run `forge test --match-contract FeeReceiptDemoTest -vv`. Expect one passing test proving successful return and reduced delivery coexist. This does not implement a crediting vault. Your exercise must independently choose and test a strict exact-receipt rule and an observed-receipt accounting rule.

For the strict policy, compare delta with requested and revert on mismatch; if the token operation is in the same transaction, propagated revert rolls back its ledger changes too. For the delta policy, add only the observed supported amount to the correct depositor's claim. Ensure callbacks cannot exploit inconsistent accounting and state your assumptions about balance reporting and later rebases. A delta check is not a universal “support all tokens” adapter.

## 7.3.3 — Model distinct failure conventions

A false-return double can expose `transferFrom(address,address,uint256) returns (bool)` and return false without moving balances. A reverting double can implement the same signature and `revert TransferRejected()`. A mode variable can choose behavior in a local test, but test the normal successful mode too: a caller that rejects every transfer avoids credit loss by ceasing to function.

When using SafeERC20, its failed call must prevent subsequent credit creation. Assert the outer rejection and unchanged credit, balances and aggregate liabilities. If using a direct typed call to a bool-returning interface, handle the bool explicitly; do not assume the EVM automatically turns false into a revert. For a missing-return test double, omit the Solidity return declaration and use a low-level/wrapper call; a strict typed ABI decoder expecting a bool can reject empty data even when a legacy token changed balances.

Separate those effects in tests. “Returned false,” “reverted,” “returned no bytes” and “returned true but delivered less” are not synonyms. A wrapper may normalize some conventions while rejecting others, and a safe integration still needs a support policy. See the pinned [SafeERC20 source](https://github.com/OpenZeppelin/openzeppelin-contracts/blob/c64a1edb67b6e3f4a15cca8909c9482ad33a02b0/contracts/token/ERC20/utils/SafeERC20.sol) for the exact implementation used in this course.

### Worked return-boundary check

The following complete pair isolates wrapper behavior without implementing the independent crediting caller. Save `src/ReturnBoundaryDemo.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {SafeERC20} from "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";
contract ReturnBoundaryDemo {
    using SafeERC20 for IERC20;
    function move(IERC20 token, address recipient, uint256 amount) external {
        token.safeTransferFrom(msg.sender, recipient, amount);
    }
}
contract FalseReturnDemo {
    function transferFrom(address, address, uint256) external pure returns (bool) {
        return false;
    }
}
contract RejectReturnDemo {
    error TransferRejected();
    function transferFrom(address, address, uint256) external pure returns (bool) {
        revert TransferRejected();
    }
}
```

Create `test/ReturnBoundaryDemo.t.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;
import {Test} from "forge-std/Test.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {SafeERC20} from "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";
import {DemoCoin} from "../src/DemoCoin.sol";
import {ReturnBoundaryDemo, FalseReturnDemo, RejectReturnDemo} from "../src/ReturnBoundaryDemo.sol";
contract ReturnBoundaryDemoTest is Test {
    function testThreeReturnModes() public {
        ReturnBoundaryDemo forwarder = new ReturnBoundaryDemo();
        FalseReturnDemo bad = new FalseReturnDemo();
        RejectReturnDemo rejected = new RejectReturnDemo();
        vm.expectRevert(abi.encodeWithSelector(SafeERC20.SafeERC20FailedOperation.selector, address(bad)));
        forwarder.move(IERC20(address(bad)), address(0xB0B), 20);
        vm.expectRevert(RejectReturnDemo.TransferRejected.selector);
        forwarder.move(IERC20(address(rejected)), address(0xB0B), 20);
        DemoCoin good = new DemoCoin(address(this));
        good.approve(address(forwarder), 20);
        forwarder.move(IERC20(address(good)), address(0xB0B), 20);
        assertEq(good.balanceOf(address(0xB0B)), 20);
    }
}
```

Run `forge test --match-contract ReturnBoundaryDemoTest -vvvv`. Expect the false-return case to become the wrapper's failure error, the reverting token's custom error to propagate, and the standard token to deliver 20 units. All three behaviors are tested in one local fixture; the outer caller is not yet maintaining liabilities. Extending it with credit requires additional rollback/owner assertions, which remain your independent task. Exact wrapper error behavior is version-specific; these observations apply to the pinned 5.4.0 source.

## 7.3.4 — Stable address, changing code behavior

An **upgradeable proxy** delegates execution to an implementation while preserving a public address and storage context. `delegatecall` runs another account's code using the caller's storage/context; it is different from an ordinary external call. An administrator or governance mechanism may change the implementation, depending on the proxy design. Therefore recording only the proxy address does not freeze behavior or authority.

An upgrade review asks who can change the implementation, under which delay/quorum, how initialization is authorized, whether storage layout remains compatible, and whether monitoring will detect changes. A code hash at the proxy itself may remain unchanged while its implementation pointer changes. The application may need an explicit policy for pausing or re-evaluating support after an upgrade. Do not implement a proxy from this introduction; bounded advanced study is available through [OpenZeppelin proxy documentation](https://docs.openzeppelin.com/contracts/5.x/api/proxy).

An **oracle** supplies externally derived information, such as a price, to onchain code. A callable oracle can still return stale, manipulated or wrong-unit data. Record asset pair, decimal scale, timestamp/freshness policy, failure behavior and who controls updates. Check bounds and units before using an answer to create liabilities. Test old data and failed reads separately from a normal answer; “function call succeeded” is not a freshness check.

## 7.3.5 — Write a support policy that can be challenged

A concrete policy states supported assets/network/addresses, exact-transfer versus fee behavior, return conventions, balance trust, rebase assumptions, callback behavior, upgrade/admin powers and how unsupported conditions fail. An allowlist narrows scope but is not a mathematical guarantee that listed assets cannot change. Tie each assumption to a test or a documented external dependency, and state what remains unverified.

For Lab Escrow, native ETH removes token transfer returns, decimals, fees/rebases and price-feed dependencies from the critical deposit path. Recipient callbacks and network/transaction evidence still remain. Narrow scope makes the security argument smaller; it does not make the system production-audited. A token extension needs a new accounting and authority review rather than merely adding an address parameter.

If a token adapter test fails, inspect actual caller/spender, allowance, transfer result, before/after units and the selected mode of the double. If a strict-policy rejection leaves changes visible, check that you propagated failure rather than caught and ignored it. If a proxy's behavior changed while the address did not, inspect its actual upgrade mechanism and revision. Do not claim a known symbol, interface or code hash alone establishes the entire trust relationship.

## Knowledge checks

Which assumptions remain after a successful balance-delta check? Why can a stable address expose changed behavior? How is an available oracle different from a fresh one? Which tests distinguish a safe caller from a caller that simply rejects every asset? Complete the [exercise](exercises/lesson03/lesson03.md) and [assessment](assessment.md). Next: [Module 08 — indexing](../module08-off-chain-indexing/README.md).
