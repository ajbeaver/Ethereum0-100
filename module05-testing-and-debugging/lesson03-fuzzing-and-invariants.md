# Lesson 5.3 — Test families of inputs and sequences

**Module:** [05 — Testing and debugging](README.md)

**Prerequisites:** [5.1](lesson01-unit-tests.md), [5.2](lesson02-traces-and-revert-data.md), and the Module 04 credit/rollback model. This chapter introduces fuzz inputs, bounds, handlers, independent models and stateful invariant checks.

## 5.3.1 — One successful example is a small claim

A deterministic test checks selected inputs. A **property** describes a relationship across many inputs: a permitted increase should raise a reading by exactly the requested amount, for example. **Fuzz testing** asks the runner to generate inputs and search for a violation. A **counterexample** is concrete input that breaks the property; preserve it as a deterministic regression test, not just a screenshot of a failed random run.

A **stateful invariant test** generates sequences of actions and checks a relationship after each action. It can expose an error that requires deposit, partial withdrawal and another user's deposit in a particular order. The word invariant means a property intended to remain true across the supported transitions; it is not proof that the runner explored every possible sequence.

A unit test, integration test, fuzz test and invariant test describe different aspects of scope and generation. A fuzz test can exercise an integration, and an invariant can be checked with deterministic inputs too. Choose the technique to challenge a stated claim rather than to collect a fashionable test label.

## 5.3.2 — Worked fuzz example with a meaningful domain

In the teaching project add `src/StepCounter.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;
contract StepCounter {
    uint256 public value;
    function add(uint96 amount) external { value += amount; }
    function subtract(uint96 amount) external {
        require(amount <= value, "insufficient");
        value -= amount;
    }
}
```

Add `test/StepCounter.t.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;
import {Test} from "forge-std/Test.sol";
import {StepCounter} from "../src/StepCounter.sol";
contract StepCounterTest is Test {
    function testFuzzAddition(uint96 rawA, uint96 rawB) public {
        StepCounter counter = new StepCounter();
        uint256 a = bound(uint256(rawA), 1, 1e18);
        uint256 b = bound(uint256(rawB), 1, 1e18);
        counter.add(uint96(a));
        counter.add(uint96(b));
        assertEq(counter.value(), a + b);
    }
}
```

Parameters make this a fuzz test. `bound` maps generated values into a deliberate supported interval; it is not an application authorization rule. The expectation `a+b` is calculated outside the contract. The bound keeps the demonstration within a domain whose arithmetic can be reasoned about. Explain why that domain is useful, and add separate rejection tests for unsupported values rather than excluding every troublesome input.

```bash
forge test --match-test testFuzzAddition --fuzz-runs 256 -vv
```

Expect 256 passing generated cases. The output reports runs and statistics rather than a proof. Keep the seed or concrete failure input if a run fails. A property that rejects every generated input with `vm.assume(false)` has learned nothing; discarded/reverting actions and successful-action counts matter.

## 5.3.3 — A complete stateful handler demonstration

A **handler** exposes a small set of meaningful test actions and translates generated values into valid calls. A **ghost variable** is test-only state modeling the expected result independently from the system under test. Create `test/StepCounterInvariant.t.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;
import {Test} from "forge-std/Test.sol";
import {StdInvariant} from "forge-std/StdInvariant.sol";
import {StepCounter} from "../src/StepCounter.sol";
contract CounterHandler is Test {
    StepCounter public immutable counter;
    uint256 public expected;
    uint256 public adds;
    uint256 public subs;
    constructor(StepCounter counter_) { counter = counter_; }
    function add(uint96 raw) external {
        uint96 amount = uint96(bound(uint256(raw), 1, 1e12));
        counter.add(amount);
        expected += amount;
        adds++;
    }
    function subtract(uint96 raw) external {
        uint256 available = expected;
        uint96 amount = uint96(bound(uint256(raw), 0, available > 1e12 ? 1e12 : available));
        counter.subtract(amount);
        expected -= amount;
        subs++;
    }
}
contract StepCounterInvariantTest is StdInvariant, Test {
    StepCounter counter;
    CounterHandler handler;
    function setUp() public {
        counter = new StepCounter();
        handler = new CounterHandler(counter);
        bytes4[] memory selectors = new bytes4[](2);
        selectors[0] = CounterHandler.add.selector;
        selectors[1] = CounterHandler.subtract.selector;
        targetSelector(FuzzSelector({addr: address(handler), selectors: selectors}));
        targetContract(address(handler));
    }
    function invariantMatchesIndependentModel() public view {
        assertEq(counter.value(), handler.expected());
    }
}
```

Add to the existing `foundry.toml`:

```toml
[invariant]
runs = 64
depth = 32
fail_on_revert = true
```

Run:

```bash
forge test --match-contract StepCounterInvariantTest -vv
```

The runner chooses action sequences, while the handler bounds each input and updates its expected amount only after successful calls. `targetSelector` limits the generated actions to the two intended functions; otherwise inherited helpers or unrelated public functions could pollute the action space. `fail_on_revert=true` makes unexpected action failures visible. Expect 64 runs with up to 32 actions per run, a passing invariant and call statistics for the targeted actions. Counts are evidence that actions were attempted, not a guarantee of all meaningful boundary combinations. Add deterministic empty, full and excessive subtraction cases separately.

## 5.3.4 — Transfer the method to credit accounting

For a two-user credit vault, track `expectedAlice` and `expectedBob` in the test. After a deposit, increase only the depositor's expected credit. After an authorized withdrawal, decrease only that owner's model. Compare each actual credit with its model after every step, then compare aggregate liabilities with available assets. A total alone cannot detect swapping Alice's and Bob's credits.

**Liability** means an obligation the application recognizes. For a vault with only unpaid credits, sum the expected users' credits and require `address(vault).balance >= liabilities`. The inequality allows unsolicited ETH that creates no user claim. A deposit should not magically credit a different user merely because the vault's balance increased. Module 06 separates active deposit principal from unpaid settlement credits in more detail.

A partial withdrawal extends the earlier full-withdrawal rule: reject zero or more than the caller's credit, reduce the caller's credit by the permitted amount, then interact, reverting on failed delivery. This is a specification for a new test fixture, not an implementation supplied for the assessment. Arrange at least one successful action for each actor, check another user's unchanged credit, and deliberately exercise zero/full/over-limit cases. A handler that always chooses an empty user or always reverts will miss the important paths.

## 5.3.5 — Interpret failures and limits

If an invariant fails after a sequence, reproduce that sequence before simplifying it. Keep the smallest useful failing prefix and expected/observed state after each action. A failing model may itself be wrong: check the written requirement and test arithmetic independently. Do not update the model by reading the contract's result and calling it an independent expectation.

When no useful actions execute, inspect targets, selector filtering, bounds and revert counters. When fuzzing fails instantly at a cast, confirm the integer range before narrowing types. When a generated actor lacks ETH, fund the test actor intentionally with `deal`; do not treat insufficient funds as the expected authorization failure. When a time-dependent branch is unreachable, include controlled time actions and define their valid range.

The [Foundry invariant guide](https://getfoundry.sh/forge/invariant-testing/) documents targets and runner behavior. The chosen run/depth limits describe the evidence you collected; they are not universal assurance settings. Security review, specification review and negative tests remain necessary. A contribution reporting a counterexample should include the seed/input sequence, versions, model and minimal reproduction.

## Knowledge checks

1. Why can a total balance assertion miss the wrong credit owner? (§5.3.4)
2. Which configuration and observations reveal an invariant campaign that did no useful work? (§5.3.3–5)
3. Why is an observed counterexample valuable even though successful fuzz runs prove little about untested inputs? (§5.3.1/5)
4. When does a handler's model cease to be independent? (§5.3.4–5)

Complete the [exercise](exercises/lesson03/lesson03.md) and [assessment](assessment.md), then [Module 06](../module06-smart-contract-security/README.md).
