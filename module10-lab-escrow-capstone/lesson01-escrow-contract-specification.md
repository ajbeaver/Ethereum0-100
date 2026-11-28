# Lesson 10.1 — Specify and build Lab Escrow in reviewable checkpoints

**Module:** [10 — Lab Escrow Capstone](README.md)

**Prerequisites:** Modules 03–07 for Solidity, interfaces, state machines, Foundry tests and accounting security; Module 09 for deployment/operation identity. Revisit the linked topic when a mechanism below is unfamiliar. This chapter gives architecture and acceptance requirements, not a completed contract implementation.

## Objectives and the system boundary

Lab Escrow is a single-chain native-ETH application. A payer creates a deposit for a payee; the payer may release before its deadline or refund at/after it. Settlement creates a withdrawable credit rather than calling the recipient. The owner later withdraws to a chosen recipient. A Python indexer reconstructs the same obligations from events.

The capstone deliberately excludes token support, cross-chain messaging, global administration, upgradeability and automatic timed execution. Those would add different authority/accounting assumptions. The contract is not a background process: a deadline permits or rejects a transaction when executed, not an automatically scheduled refund.

## 10.1.1 — Checkpoint A: a written transition model

Before choosing storage syntax, draw the states `Missing`, `Active`, `Released`, `Refunded`. `Missing` is the zero/default state for an ID with no record. IDs start at 1 and increase by one for successful openings. Keep historical records after settlement. Each deposit retains payer, payee, original amount in wei and deadline as a Unix timestamp.

| Method | Preconditions | Committed effects |
|---|---|---|
| `open(address payee,uint256 deadline)` payable returns ID | Positive value; nonzero payee distinct from payer; deadline strictly in future | Create Active record with payer=`msg.sender` and amount=`msg.value`; increase active principal; consume next ID |
| `release(uint256 id)` | Active; caller is payer; timestamp < deadline | Mark Released; reduce active principal; credit original principal to payee; increase unpaid credits |
| `refund(uint256 id)` | Active; caller is payer; timestamp >= deadline | Mark Refunded; reduce active principal; credit original principal to payer; increase unpaid credits |
| `withdraw(address payable recipient)` | Caller has positive credit; nonzero recipient | Clear caller credit; reduce unpaid total; transfer exactly the old credit; revert on transfer failure |

Expose getters for a deposit's original parties/amount/deadline/state, credit per owner, total active principal and total unpaid credit. You may choose getter names; publish their exact ABI signatures in `design.md` before integrating the indexer. Use stable error semantics and custom errors as taught in Modules 03/05. An unknown ID must not behave like a zero-value active deposit.

These requirements are your contract, not a suggested happy path. For each row, identify success, rejection and unchanged-state tests. Include exact boundary timestamps and repeated calls. A reverted open should not permanently consume an ID. A wrong caller must not mutate state even when value/deadline conditions otherwise pass.

## 10.1.2 — Checkpoint B: ledger obligations before payout code

Let active principal be the sum of amounts in Active deposits. Let unpaid total be the sum of all owners' credits. The required solvency relation is:

```text
contract ETH balance >= active principal + unpaid total
```

An equality is expected in ordinary controlled flows, but unsolicited ETH can increase assets without granting an entitlement. Do not distribute a surplus by inventing a deposit or increasing every owner's credit. Module 06 teaches why balance and recognized liability are separate values.

For a worked bookkeeping trace, a fictional unrelated vault starts with a 5-wei active claim and a 3-wei unpaid claim, holding 8 wei. Settling the active claim changes totals to 0 active and 8 unpaid without moving ETH. A subsequent successful withdrawal of 3 decreases unpaid/assets to 5. A failed payout leaves its owner's claim and totals unchanged. Work through the same invariants for your own capstone cases with different parties/amounts before running tests.

A common defect subtracts active principal twice, or adds credit without removing the active obligation. Another changes total credit but assigns it to the wrong owner. Aggregate solvency alone will not detect every ownership error. Assert per-record and per-owner state as well as totals.

## 10.1.3 — Checkpoint C: control transfer is an explicit boundary

A payout calls executable recipient code. Update the caller's credit and unpaid total before the interaction, protect nested withdrawal, and revert the whole operation if the transfer fails. A reentrancy guard is a defense at specified entries, not a replacement for consistent accounting at every observable callback point.

Settlement must make no recipient call: it only moves an obligation from active principal to owner credit. This lets a rejecting payee fail its own withdrawal without blocking a payer's release/refund or another user's withdrawal. The recipient of payout can differ from the credit owner; sending to Carol does not make Carol the owner of Bob's earlier credit.

Review callbacks into every externally reachable operation. A callback may attempt nested withdrawal, unrelated release/refund or a new legitimate open. For each, state whether it is allowed, which actor/record it concerns and why invariants hold. Do not label all code-bearing accounts malicious or exclude legitimate contract wallets merely to avoid reasoning about the boundary.

Reuse the testing mechanisms from Module 05 and attack-fixture method from Module 06, but write your own capstone assertions from this transition model. Fund an unrelated honest user's claim so an attempted double payment can reveal loss. Have the attacker record/catch a rejected callback when needed, so a secure payout can still succeed rather than simply making every contract recipient unusable.

## 10.1.4 — Checkpoint D: an event contract for independent replay

Emit exactly one corresponding event per successful operation. Use these canonical signatures and indexed fields:

| Event | Indexed arguments in topic order | Unindexed data words |
|---|---|---|
| `Opened(uint256,address,address,uint256,uint256)` | id, payer, payee | amount, deadline |
| `Released(uint256,address,uint256)` | id, payee | credited amount |
| `Refunded(uint256,address,uint256)` | id, payer | credited amount |
| `Withdrawn(address,address,uint256)` | credit owner, recipient | withdrawn amount |

Argument names do not enter topic-zero hashing, but order/types/indexing determine decoding. Document exact schemas and compute topic hashes with Cast as in Modules 04/08. A failed/reverted operation must leave no surviving event or accounting mutation.

For withdrawal, emit after accounting effects and before the external call. A permitted callback that opens another deposit should produce its nested Opened event after the outer Withdrawn, matching causal ledger order. If payout later reverts, both the prepared withdrawal event and nested effects/logs revert. Emission before interaction does not create a successful-payment record from a reverted transaction.

Events and getters are independent interfaces describing the same model. An event must include enough information for deterministic replay; a getter helps verify reconstructed state. Emitting a plausible event is not a substitute for correct storage, and correct storage does not repair a missing event for an indexer.

## 10.1.5 — Implementation checkpoints and tests

Start an empty capstone project; pin Solidity 0.8.30, Cancun target and the taught Foundry test dependency. Do not copy an old student exercise directory or silently overwrite it. Implement and review in this order:

1. Types, storage, getters and opening. Test default Missing records, initialization, invalid open inputs and ID progression.
2. Release/refund without external calls. Test correct owner, exact deadline, every invalid state and repeated settlement.
3. Withdrawal effects and interaction. Test no credit, zero recipient, successful alternate recipient, rejected payout and callback behavior.
4. Event interface and causal order. Decode real receipts and compare fields with storage effects, including rollback and nested-call ordering.
5. Multi-user accounting and bounded action sequences. Derive expected outcomes from a transition table; fuzz/invariants explore inputs but do not define correctness for you.

Each checkpoint has evidence: source revision, test names/results, pre/post state and explanation of any failing case. A large final test dump without requirement mapping makes omissions hard to see. When a test fails, isolate the first incorrect transition using traces; do not weaken the specification to make the implementation pass.

## Ordering, limits and readiness

Two operations can compete around a deadline or shared state. Validation uses execution-time state and timestamp, not the user's submission time. If release executes before deadline it can succeed; a later competing refund then sees a terminal state and must reject. If refund executes at/after deadline first, release must reject. Nonce ordering only constrains one sender's transactions; broader block ordering and stale simulations remain operational concerns.

There is no global history loop or automatic payout to all depositors. Those would introduce gas/liveness risks. This design's small scope enables a clear security argument; it is not a production audit or a promise that every unmodeled adversarial interaction is harmless.

Before the [exercise](exercises/lesson01/lesson01.md), explain why settlement changes liabilities without moving assets, why withdrawal's recipient need not own credit, why default state must be Missing, and why event-before-interaction ordering matters. Revisit Modules 04/06 if the call/rollback trace is unclear. Next: [indexer integration](lesson02-indexer-and-reconciliation.md). Reference: [Solidity security considerations](https://docs.soliditylang.org/en/latest/security-considerations.html).
