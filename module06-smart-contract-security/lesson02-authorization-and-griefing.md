# Lesson 6.2 — Authority, progress and transaction ordering

**Module:** [06 — Smart-contract security](README.md)

**Prerequisites:** [6.1](lesson01-reentrancy.md), caller frames/custom errors from Module 03, the TimedRecord state machine from 4.3, and Forge actor/time controls from 5.1.

## 6.2.1 — Specify who may do what to which object

**Authorization** decides whether the current actor may perform an action on a particular record under its current state. An address being known is insufficient. A payer may release one active deposit but have no authority over another payer's deposit. Separate the payer, payee, credit owner, payout recipient, operator and outsider instead of calling all of them “user.”

An **authority matrix** puts actions in rows and actors in columns. Each cell states allowed/rejected and any condition. For a time-limited reservation, an owner can cancel before expiry, a beneficiary can claim under the agreed rule, and an outsider can do neither. Include role changes and administrative functions: a perfect withdrawal check is ineffective if anyone can replace its owner.

Two dimensions matter. **Safety** prevents forbidden outcomes, such as unauthorized payment. **Liveness** concerns legitimate progress, such as an entitled owner eventually withdrawing. Rejecting every call preserves assets in a trivial sense but fails the service. **Griefing** exploits a way to prevent others' progress even when the attacker cannot directly take their funds.

## 6.2.2 — Work through a relay boundary

In `Alice → Relay → Target`, Target sees `msg.sender=Relay`. `tx.origin` denotes the transaction's original sender, Alice in this ordinary example. A target checking `tx.origin==owner` can mistake Alice interacting with an intermediary for Alice authorizing the intermediary's downstream action. This is why the immediate-caller boundary, not presence at the beginning of the transaction, must enforce the application's supported authority model.

The following local teaching pair exposes that distinction without implementing the independent TimedRecord task. Save `src/RelayDemo.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;
contract OriginGate {
    address public immutable owner;
    uint256 public edits;
    constructor(address owner_) { owner = owner_; }
    function edit() external {
        require(tx.origin == owner, "origin");
        edits++;
    }
}
contract CallerGate {
    address public immutable owner;
    uint256 public edits;
    constructor(address owner_) { owner = owner_; }
    function edit() external {
        require(msg.sender == owner, "caller");
        edits++;
    }
}
contract RelayDemo {
    function forward(address target) external {
        (bool ok, bytes memory data) = target.call(abi.encodeWithSignature("edit()"));
        if (!ok) assembly { revert(add(data, 32), mload(data)) }
    }
}
```

The relay bubbles returned failure bytes with a short assembly block. `bytes` in memory starts with its length; `add(data,32)` points at its contents, and `mload(data)` obtains the length. You need not write assembly for the exercise: a typed relay calling a known target method propagates its revert automatically. This demo uses a low-level call only to share one relay across both target types.

In a test, create both gates with Alice as owner and a new relay. `vm.prank(alice, alice)` sets both immediate caller and origin for the next call. Forward once to OriginGate and assert `edits==1`; then expect the CallerGate's exact `Error("caller")` bytes, prank Alice/origin again, and forward to CallerGate, asserting its edits remain zero. This is a real negative comparison: changing only the target's authority rule changes the downstream result. To call a typed relay, use an interface declaring `edit()` and `TargetInterface(target).edit()` instead.

A contract wallet can be a legitimate owner. Caller-based authorization permits that wallet when explicitly assigned authority; an “EOAs only” rule unnecessarily excludes it and can rely on invalid account-code assumptions. EIP-7702 delegation also makes blanket account classifications unsafe. These mechanisms are deployed context; you are not asked to implement smart-account signing here.

## 6.2.3 — Isolate delivery failure

A push-payment loop that pays every claimant in one transaction can be blocked by one reverting recipient. If the whole transaction reverts, previous payments roll back too. If it ignores failures, it may wrongly erase unpaid claims. A growing loop can also eventually exceed available gas even with cooperative recipients. Both are availability failures, for different reasons.

A **pull payment** records a claim and lets its owner request a later withdrawal. A rejecting receiver then blocks that delivery rather than everybody's settlement. Letting the owner select another recipient can recover from an incompatible receiver, provided the contract debits only `credit[msg.sender]`. The destination is not the owner of all claims. A stranger must never pass Alice as a recipient and thereby gain permission to consume Alice's credit.

A test for failure isolation needs two independent users. Arrange a credit for each; fail one withdrawal through a rejecting receiver; verify its credit remains; then prove the other user can still withdraw. Also test that neither can name the other as a credit owner. Check actual gains and each credit after every step. The receiver's behavior belongs in your threat model, not in an assumption that every address accepts ETH.

## 6.2.4 — Ordering is a security input

Transactions execute sequentially in a selected block order. The same permitted calls can yield different outcomes in different orders. A **front-running** opportunity arises when someone sees a pending operation and submits another intended to execute before it. **Transaction-ordering dependence** means the application outcome depends on that order. **MEV** describes value associated with selecting, ordering or excluding transactions; not all ordering dependence is a reentrancy attack.

For a worked example, a public “first caller wins” reward can be claimed by whichever valid transaction executes first, regardless of who discovered the opportunity first. A nonce orders one plain sender's transactions; it does not establish a global arrival order across senders. A higher fee is not a universal execution-order guarantee. Builders, proposers and L2 sequencers have distinct inclusion roles discussed elsewhere in the course.

Do not fix this by making data cosmetically private in Solidity: replicated state and submitted calldata are observable. Depending on the application, defenses can include user-specified price/quantity bounds, deadlines, explicit authorization, commit/reveal protocols or an auction designed around ordering. Each adds assumptions; a commit/reveal scheme must define binding, disclosure deadlines and non-reveal handling. These advanced protocols are not prerequisites for the fundamental exercises. For a local comparison, restore the same starting state, swap two independent actors' calls and compare outcomes without claiming Anvil reproduces a real builder market.

## 6.2.5 — Boundary tests and operational limits

For a deadline rule `release` before and `refund` at/after expiry, test `deadline−1`, `deadline`, and `deadline+1`. Use `vm.warp` for in-process tests and the taught Anvil timestamp/mining controls for RPC experiments. Obtain IDs/deadlines before applying a one-call prank. Test each authority path with a valid time/state first, then the time boundary with an authorized actor so the rejection reason is unambiguous.

If an outsider test fails for the wrong reason, inspect setup and guard order; exact errors expose which branch ran. If a relay test unexpectedly has the original actor as `msg.sender`, you may have called the target directly. If an owner-selected recipient test consumes somebody else's credit, the key used for debiting is wrong. If one failure blocks another user's later action, inspect global locks and shared failure state.

This chapter's role matrix is useful review evidence for maintainers, wallet integrations and auditors. The [Solidity tx.origin warning](https://docs.soliditylang.org/en/v0.8.30/security-considerations.html#tx-origin) is an authoritative starting point; [Ethereum MEV documentation](https://ethereum.org/developers/docs/mev/) supplies ecosystem context. Ordering-policy research does not replace basic authorization and liveness tests.

## Knowledge checks

Which actor must a credit withdrawal debit? Why does a recipient's rejection not justify erasing its credit? How can two individually valid calls have an unsafe order-dependent outcome? Why does a sender nonce not solve cross-user ordering? Complete the [exercise](exercises/lesson02/lesson02.md), then [accounting and review](lesson03-accounting-and-review.md).
