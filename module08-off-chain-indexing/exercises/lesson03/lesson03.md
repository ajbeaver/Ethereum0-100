# Exercise 8.3 — Detect and recover a replaced suffix

**Textbook:** [Detect and recover a replaced suffix](../../lesson03-reorg-recovery.md)

## Prerequisites and starting state

Complete Exercises 8.1–8.2 and Lesson 8.3. Extend your own journal design; do not use a hidden course implementation. For the live experiment recreate the complete textbook SignalFeed from Module 04 on a fresh pinned-Cancun Anvil, adapt your event-schema decoder to its Sampled schema, and record creation identity. Keep this separate from synthetic ReadingSet tests.

## A — Predict

A saved checkpoint is height 9/hash X while the current endpoint reports head 8. Explain what the display should say and which read would distinguish unavailable evidence from a shorter current history. Compare this with a successful no-log result for a valid range.

## B — Build the recovery case

Extend your journal with checkpoint-hash verification and a documented short-chain rebuild policy. Take a snapshot after feed deployment. Choose and submit a report, index it and retain old receipt/block/checkpoint/projected state. Restore the snapshot successfully, submit a report with different calldata for the same sensor, and detect the stale checkpoint. Verify retained deployment identity, rebuild and show only replacement history contributes to the final view.

Record the original and replacement evidence separately in `recovery.md`. Use your manually predicted latest-reading table as the independent oracle; SignalFeed need not store a reading getter. Show an empty range's checked hash also participates in progress. Then restart the whole node and demonstrate refusal under the stale creation record before any reimport.

## C — Reason about limits

Explain why chain ID alone cannot detect either changed suffix or reset, why rebuilding after redeploying would be a different experiment, and why Anvil does not demonstrate mainnet finality. Save code/tests plus `lesson03-answers.md`. Prerequisites: §8.3.1–2 checkpoint/rebuild, §8.3.3 snapshot commands, §8.3.4 identity, §8.3.5 pinned verification and §8.3.6 failure policy.

**Status:** Not submitted
