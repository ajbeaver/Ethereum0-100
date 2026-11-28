# Exercise 4.2 — Payable calls

**Textbook:** [Payable calls](../../lesson02-payable-calls.md)

## Readiness

Complete Lesson 4.2 including its complete receipt/rejection fixtures. Use a new independent project and local node, not the textbook OneClaimDemo as a submission. This is a local learning ledger, not a production vault.

## A — Predict

A withdrawal clears its credit and then its low-level payment returns false. Predict storage/assets when the caller reverts and when it ignores false. Trace which receive/callback code ran before the decision.

## B — Implement per-user credits

Build `src/LocalCredits.sol`: `deposit()` accepts positive ETH and adds the caller's credit; `credit(address)` reads it; `withdraw(address payable recipient)` withdraws the caller's full positive credit to a nonzero recipient. Apply effects before interaction and revert on payment failure. Implement a separate `RejectEther` fixture whose payable receive rejects.

Show ordinary payout, rejected payout and recovery to another recipient. Use two users to show one user's attempt leaves the other's credit intact. Compare contract balance and obligations; account for transaction fees when measuring a sender's balance. Retain receipts/getters and whether failures were simulations or included transactions. Module 06 adds stronger adversarial/reentrancy tests; do not claim these observations alone establish security.

## C — Explain failure isolation

Why should failed payment preserve a claim? Contrast per-user withdrawal with a single batch push loop containing one rejecting recipient. Identify one remaining callback risk even after effects precede interaction.

## Submission and prerequisite check

Save source/configuration and predictions/evidence/design in `lesson02-answers.md`. §4.2.1–2 teaches dispatch/call syntax, §4.2.3–4 complete deployment/failure/recovery, §4.2.5 obligations/isolation; mappings/positive payable checks come from Module 03. No receiver fixture is required without a taught example.

**Status:** Not submitted
