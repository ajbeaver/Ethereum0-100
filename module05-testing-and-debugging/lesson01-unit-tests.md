# Lesson 5.1 — Build a test that can disagree with your code

**Module:** [05 — Testing and debugging](README.md)

**Prerequisites:** Modules 03–04: constructors, mappings, custom errors, `msg.sender`, calls, rollback and state machines. Install Foundry through [setup](../setup.md). No prior testing framework knowledge is assumed.

## Learning objectives

Create a reproducible Forge project, arrange isolated fixtures, simulate different actors, check precise rejection reasons and unchanged state, and explain the difference between a tested expectation and an implementation repeating itself.

## 5.1.1 — A test is an executable claim

A contract that compiles is grammatically acceptable to its compiler; it may still credit the wrong user. A test supplies a starting state and an operation, then compares observations with an independently justified expectation. **Arrange, act, assert** is a useful order: prepare the fixture, perform the operation, check the result. A **fixture** is the deliberately constructed starting state, including actors, balances, deployed contracts and time.

A **unit test** focuses on a bounded component behavior. An **integration test** checks interacting components, such as a vault and recipient. The boundary depends on the claim: a single Solidity test can deploy several components. Neither label alone establishes thoroughness. Forge executes tests in its own EVM environment; ordinary tests do not need an Anvil process or RPC URL. Anvil remains useful for client/node integration experiments.

## 5.1.2 — Start a separate demonstration project

Use a fresh directory outside existing coursework. Do not run initialization over a completed exercise. From that new project's root:

```bash
forge init --empty --no-git --no-deps testing-demo
cd testing-demo
forge install foundry-rs/forge-std@v1.9.7 --no-git
forge --version
git ls-remote https://github.com/foundry-rs/forge-std.git refs/tags/v1.9.7
```

`--no-deps` prevents initialization from installing an unpinned default library before the explicit install. `forge-std` supplies assertions and the `vm` test interface. The tag resolved to `77041d2ce690e692d6e03cc812b57d1ddaa4d505` when checked 2026-11-27; record the revision and tool version rather than installing an unnamed latest branch. `--no-git` avoids nesting Git bookkeeping in this disposable demonstration; it does not make the library part of Ethereum. Save this `foundry.toml`:

```toml
[profile.default]
src = "src"
out = "out"
libs = ["lib"]
solc = "0.8.30"
evm_version = "cancun"
remappings = ["forge-std/=lib/forge-std/src/"]
```

The compiler version controls the source translation, the EVM target controls generated instruction compatibility, and the test runner supplies the execution environment. Those are separate choices, not a statement that Cancun is today's newest mainnet upgrade.

## 5.1.3 — A complete worked fixture

Create `src/LimitBox.sol` with the following teaching contract. It stores one reading and one authorized operator; it is not a credit vault or a completed exercise implementation.

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;
contract LimitBox {
    error Unauthorized(address caller);
    error TooLarge(uint256 supplied);
    address public immutable operator;
    uint256 public reading;
    constructor(address operator_) { operator = operator_; }
    function set(uint256 next) external {
        if (msg.sender != operator) revert Unauthorized(msg.sender);
        if (next > 100) revert TooLarge(next);
        reading = next;
    }
}
```

Now create `test/LimitBox.t.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;
import {Test} from "forge-std/Test.sol";
import {LimitBox} from "../src/LimitBox.sol";
contract LimitBoxTest is Test {
    LimitBox box;
    address alice = address(0xA11CE);
    address bob = address(0xB0B);
    function setUp() public { box = new LimitBox(alice); }
    function testOperatorCanSet() public {
        vm.prank(alice);
        box.set(23);
        assertEq(box.reading(), 23);
    }
    function testOutsiderPreservesReading() public {
        uint256 beforeReading = box.reading();
        vm.expectRevert(abi.encodeWithSelector(LimitBox.Unauthorized.selector, bob));
        vm.prank(bob);
        box.set(23);
        assertEq(box.reading(), beforeReading);
    }
    function testInitialStateIsIndependent() public view {
        assertEq(box.reading(), 0);
    }
}
```

`is Test` inherits helpers; `setUp()` establishes a fresh fixture for each ordinary test. A change made by `testOperatorCanSet` does not carry into the initial-state test. A Solidity address literal here names a test actor; its private key is not needed because `vm.prank` simulates caller context inside tests.

`expectRevert` declares what the next relevant call must return on failure. `abi.encodeWithSelector` constructs the expected error selector plus encoded arguments; the assertion checks the caller is actually Bob, not merely that some error occurred. `vm.prank` changes the next applicable external call's sender. Place it immediately before the intended operation: an external getter between the prank and `set` can consume it. Cheatcodes are test facilities; deployed application code cannot demand that other nodes honor a prank.

Run:

```bash
forge test --match-contract LimitBoxTest -vv
```

Expect three passing tests and zero failures. Gas figures and execution order can differ across versions; the semantic claims are authorized update, precise outsider rejection with preserved state, and fixture independence. If the wrong-caller test unexpectedly succeeds, the test fails rather than silently accepting it.

## 5.1.4 — Rejection needs more than a red result

A broad `vm.expectRevert()` accepts any revert. It can hide an authorization regression if a later arithmetic error happens instead. Check the exact error and relevant post-state. For a payable operation also inspect credits, aggregate liabilities and recipient balances, not only the returned error. A test should fail if the wrong party is credited even when the total is correct.

To test a time boundary, obtain its value before the prank, then use `vm.warp(deadline)` to set the next test execution timestamp. `vm.deal(alice, 2 ether)` sets Alice's test ETH balance; it does not transfer ETH from a faucet. `vm.roll(height)` changes the test block-number environment; it does not create a real historical block chain. Use each control only for the condition being tested. Exact `<` versus `>=` boundary tests belong beside the happy path.

For multiple calls from one simulated actor, `vm.startPrank(alice)` persists until `vm.stopPrank()`. Stop it explicitly so another actor's actions are not accidentally authorized. Prefer short actor scopes. Snapshot relevant state before a rejection and compare afterward; copying the same production formula into the assertion can reproduce the same bug.

## 5.1.5 — Troubleshooting and wider practice

An import error usually means the library/remapping or project root is wrong. Check `pwd`, `forge config`, the `lib/forge-std/src/Test.sol` path and pinned installation. “No tests found” usually means a missing `test` prefix, wrong directory or overly narrow match. A constructor error belongs to fixture setup, not the intended assertion. Compiler download failures require fixing the pinned toolchain, not removing the version constraint. Do not mix an Anvil address from another deployment into an in-process test fixture.

CI, a project's automated checks, can rerun these tests on changes. Passing CI establishes the selected checks under their configuration, not application safety against every actor. Preserve the requirements and expected outcomes as reviewable evidence so another engineer can challenge whether the tests check the right thing. The [official Forge testing guide](https://getfoundry.sh/forge/writing-tests/) documents naming and runner behavior; the installed version's help resolves syntax differences.

## Knowledge checks

1. Which observation distinguishes precise authorization rejection from a later unrelated revert? (§5.1.3–4)
2. Why should two tests not depend on their execution order? (§5.1.1–3)
3. What would `deal`, `prank`, `warp` and `roll` each change, and which production guarantees do they not demonstrate? (§5.1.4)
4. What independent expected value would detect credit assigned to the wrong recipient? (§5.1.4)

Complete the [independent exercise](exercises/lesson01/lesson01.md), then continue to [traces and revert data](lesson02-traces-and-revert-data.md).
