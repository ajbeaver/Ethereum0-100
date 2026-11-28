# Exercise 4.3 — State machines

**Textbook:** [State machines](../../lesson03-state-machines.md)

## Readiness

Complete Lesson 4.3, records/callers/events from Modules 03–04 and local snapshot/time controls. Use fresh disposable Anvil only. Keep a clean snapshot before terminal transitions.

## A — Predict

For deadline 100, give release/refund permission at 99, 100 and 101, first for an active record's payer, then for an outsider and then for a released record. Distinguish time predicate from complete authorization.

## B — Implement a nonpayable timed record

Build `src/TimedRecord.sol` with states Missing, Active, Released, Refunded (in that order). `open(address payee,uint256 amount,uint256 deadline)` returns an increasing ID starting at 1, records payer `msg.sender`, requires positive numeric amount, nonzero payee distinct from payer and future deadline. `release(uint256)` requires Active/payer/before deadline; `refund(uint256)` requires Active/payer/at-or-after deadline. Terminal records remain queryable. `lookup(uint256)` returns payer, payee, amount, deadline and state ordinal. Store amounts only; no ETH or credit/payout behavior yet.

Expose matching transition events of your own documented design. Demonstrate legal progress and wrong actor/state/time rejections, including an exact included equality case using taught Anvil controls and observed block timestamp. Verify unchanged state on rejection. Use separate records or restored snapshots for mutually exclusive branches; do not mislabel a terminal rejection as a time test.

## C — Reason about ordering

Explain why `<=` release and `>=` refund allow competing time-valid outcomes at equality, and why state guards still prevent both from committing sequentially. Explain how the strict/inclusive policy removes that accidental order-dependent choice.

## Submission and prerequisite check

Save source/configuration and predictions, transition table, commands/outputs and design reasoning in `lesson03-answers.md`. §4.3.1–3 teaches policy/model, §4.3.4–5 time/mining/snapshots, §4.3.6 evidence and precise independent interface. No production timestamp changes or automated test library is required yet.

**Status:** Not submitted
