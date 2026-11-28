# Lesson 7.1 — Read the token ledger and its spending authority

**Module:** [07 — Tokens and composition](README.md)

**Prerequisites:** Modules 02–06: ABI calls, mappings, actors, revert behavior, callback/security reasoning and local Forge tests. No prior token implementation is assumed.

## 7.1.1 — A token balance is not an account's ETH

An ERC-20 contract maintains a ledger of fungible units: any unit in that ledger is interchangeable with another. `balanceOf(owner)` reads that ledger, not the account's native balance returned by `eth_getBalance`. Identify the token by network and contract address. A symbol such as “USD” is display metadata, not an asset identity or claim of backing.

**Decimals** express a display convention. With six decimals, 1.25 display tokens correspond to 1,250,000 base units. Store and calculate integer base units; do not round accounting through floating-point display values. Decimals do not change the ledger arithmetic. Metadata functions are optional in the core ERC-20 specification, so a generic client needs an explicit policy when they are absent.

The normative [ERC-20 specification](https://eips.ethereum.org/EIPS/eip-20), Methods and Events, defines transfer and approval conventions. A “Final” standard is not a certificate that an arbitrary token implements it honestly. Distinguish the specification, a library implementation and the deployed contract/version you are actually calling.

## 7.1.2 — Owner, spender and recipient are three roles

`transfer(to, amount)` moves the caller's units. `approve(spender, amount)` sets authority; it does not transfer units. `allowance(owner, spender)` reads that authority. `transferFrom(from, to, amount)` is a delegated operation whose caller consumes authority granted by `from`. The recipient can be a different address entirely.

Suppose Mira has 700 base units and grants a service 90 units of finite allowance. The service transfers 25 to a merchant. Mira holds 675, the merchant gains 25, and 65 allowance remains. The service need not receive tokens itself. Allowances for different spenders belong to separate owner/spender pairs; an update to one must not alter another.

An approval replacement sets a new amount, not necessarily “that many more units in total.” A spender may spend the old allowance before the replacement executes and then use the new allowance afterward. This is an ordering problem, not fixed by hiding the pending UI. Narrow permissions and suitable approval-update workflows need an explicit policy. Infinite-allowance conventions in particular implementations are separate from the finite arithmetic used in the course.

## 7.1.3 — Observe an established implementation locally

Use a fresh `token-demo` project with the pinned forge-std setup in 5.1. Install a specified library revision, then add its remapping:

```bash
forge install OpenZeppelin/openzeppelin-contracts@v5.4.0 --no-git
git ls-remote https://github.com/OpenZeppelin/openzeppelin-contracts.git refs/tags/v5.4.0
```

The tag resolved to `c64a1edb67b6e3f4a15cca8909c9482ad33a02b0` on 2026-11-27. In the existing `[profile.default]`, keep compiler 0.8.30, target Cancun and these remappings:

```toml
remappings = ["forge-std/=lib/forge-std/src/", "@openzeppelin/contracts/=lib/openzeppelin-contracts/contracts/"]
```

Create `src/DemoCoin.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;
import {ERC20} from "@openzeppelin/contracts/token/ERC20/ERC20.sol";
contract DemoCoin is ERC20 {
    constructor(address holder) ERC20("Demo Units", "DU") {
        _mint(holder, 700_000_000);
    }
    function decimals() public pure override returns (uint8) { return 6; }
}
```

Inheritance supplies the reviewed ledger operations; the constructor mints a deliberately fixed demonstration supply. `_mint` is an internal library method, not a public permissionless mint endpoint. The decimals override changes the display convention, not the integer minted.

Create `test/DemoCoin.t.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;
import {Test} from "forge-std/Test.sol";
import {DemoCoin} from "../src/DemoCoin.sol";
contract DemoCoinTest is Test {
    function testThreeDistinctRoles() public {
        address mira = address(0xA11CE);
        address service = address(0xB0B);
        address merchant = address(0xCA20);
        DemoCoin coin = new DemoCoin(mira);
        vm.prank(mira);
        assertTrue(coin.approve(service, 90_000_000));
        assertEq(coin.balanceOf(mira), 700_000_000);
        vm.prank(service);
        assertTrue(coin.transferFrom(mira, merchant, 25_000_000));
        assertEq(coin.balanceOf(mira), 675_000_000);
        assertEq(coin.balanceOf(merchant), 25_000_000);
        assertEq(coin.allowance(mira, service), 65_000_000);
    }
}
```

Run `forge test --match-contract DemoCoinTest -vv`. Expect one passing test. The assertions interpret integer ledger effects, not ETH transfers. On a public network the conventional transaction sender would still need the appropriate fee asset unless a separate sponsored-account mechanism paid it. In-process pranks do not demonstrate custody of the real actor's key.

## 7.1.4 — Return values are part of accounting

A token function can revert, return true, return false, or in some deployed nonstandard tokens return no bytes. An outer transaction can succeed even when an inner token call returned false, if its caller ignores that result. Crediting a deposit anyway creates an unfunded obligation.

OpenZeppelin's [SafeERC20](https://docs.openzeppelin.com/contracts/5.x/api/token/erc20#SafeERC20) handles common token return conventions: supported successful calls may return true or no data, while false/failing calls are rejected. It does not prove the token delivered the requested quantity, prevent later rebasing, certify the token's administrator, or make the surrounding caller reentrancy-safe. Pin the actual library source rather than assuming future versions have identical internals.

To use it, import `IERC20` and `SafeERC20`, then write `using SafeERC20 for IERC20;`. A call such as `token.safeTransferFrom(msg.sender, address(this), amount)` asks the token to consume the caller's allowance to this contract. The spender is the contract executing the token call, not the human who submitted the outer transaction. Update obligations only after the supported asset's actual transfer behavior has been established, while considering callback consistency. Lesson 7.3 develops the broader accounting policy.

## 7.1.5 — Simplified fixtures and standard reading

Your exercise asks for a small finite-allowance ledger, not an ERC-20 implementation to deploy publicly. Its essential state is `mapping(address => uint256)` for balances and a nested mapping for owner/spender allowances. A delegated transfer checks the caller's allowance and the owner's balance, reduces the relevant allowance and balance, then increases the recipient balance. Rejection must preserve all three. Account for zero addresses, metadata, supply, events, zero-value operations and other omitted standard behaviors explicitly instead of labeling an incomplete fixture “compliant.”

Read Methods → `approve`, `transferFrom`, and the return-value note in the standard before defining your supported behavior. Extract subject, condition and required effect, then convert one into a negative test. You have enough Solidity and testing tools to implement your own fixture; copying a library's full source is not the independent task.

If the library import fails, verify project root, revision and remapping. If allowance is zero, inspect which contract actually called `transferFrom`. If token balances change but ETH balances also differ, separate gas/value from token-unit accounting. If a UI shows an implausible amount, verify decimals and address/network before changing the ledger.

## Knowledge checks

Who consumes an allowance, and can they direct tokens to another recipient? Why is metadata not asset identity? What can SafeERC20 establish, and what remains outside its contract? How can allowance replacement depend on ordering? Complete the [exercise](exercises/lesson01/lesson01.md), then [ERC-721](lesson02-erc-721-ownership-and-callbacks.md).
