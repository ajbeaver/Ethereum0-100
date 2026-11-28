# Exercise 0.2 — Explain a transition through its consequences

**Textbook:** [Lesson 0.2](../../lesson02-architectural-turning-points.md)\
**Prerequisites:** Lesson 0.1 and its boundary reasoning. No fee arithmetic or protocol implementation is required.

## A — Predict

A developer says, “London replaced the fee auction, so users no longer need to worry about expensive transactions.” Before reading the assigned source, identify what you would need to know to evaluate that claim. Separate capacity, pricing and the amount sent.

## B — Investigate

Create `transition-review.md`. Using the [fixed EIP-1559 and London source assignment](../../sources.md), read Motivation and Rationale and locate activation context in the fork history. Explain the original fee-selection problem, the adopted mechanism at a conceptual level, one benefit and one remaining limitation. For each historical claim, retain source title, URL/revision, section and date checked. Distinguish an author's motivation from evidence of a measured outcome.

Then explain two present developer consequences: one for interpreting a wallet's fee terms and one for presenting observed execution costs. You need not derive the pricing formula; Module 01 teaches it. Evaluate the original statement using your evidence rather than merely labeling it true or false.

## C — Transfer the method

Choose either the Merge or programmable accounts from §0.2.6/8. Apply the same problem/decision/tradeoff/consequence method using the textbook and its linked primary reference. Explain one old assumption a modern developer should stop generalizing. If access fails, use the chapter's baseline and identify the missing external verification. Do not write an exhaustive chronology or reproduce the worked EIP-150 table as your answer.

## Completion evidence

Save predictions, causal explanation, source notes and contemporary implications in `transition-review.md` beside this specification. Review §0.2.1 and §0.2.9 if you cannot distinguish a proposal's publication date from activation. Completion requires a supported causal explanation, not a list of upgrade names or memorized dates.
