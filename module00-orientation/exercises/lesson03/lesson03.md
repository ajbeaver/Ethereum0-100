# Exercise 0.3 — Investigate two capability claims

**Textbook:** [Lesson 0.3](../../lesson03-specifications-and-roadmap.md)\
**Prerequisites:** Lessons 0.1–0.2 and §0.3.1–5. Browser reading only; no signing, delegation, client deployment or pseudocode implementation.

## A — Predict

A page labels an EIP “Final”; another reports a feature testing on a testnet. Predict what you can infer about mainnet from each statement alone and what evidence is missing.

## B — Collect bounded source evidence

Create `status-investigation.md` comparing EIP-7702 and EIP-7732. Use the [capability source packet](../../sources.md): headers, Abstract, Motivation, Security Considerations headings, linked upgrade pages and the four specified mainnet config fields. Read only enough to identify each mechanism, its security concern and its evidence trail. Follow a dependency only if it prevents that bounded understanding.

For each mechanism record the claim, network, fixed source revision, current document status if checked, deployment evidence, check date, remaining uncertainty and a developer consequence. Classify document maturity separately from deployment. Describe what a finite config epoch or sentinel can establish and why it is not a live-chain measurement. Do not infer universal support on L2s or all wallets.

Identify one Security Considerations topic for each and explain the next question it raises; no exploit construction is required. Record a concrete unknown rather than claiming to have audited the design.

## C — Evaluate changes and uncertainty

Compare the fixed reading with a current rendered page. If the source changed, explain whether document status, network deployment or merely wording changed, using evidence. If you cannot access current sources, explicitly report current status unverified and evaluate the dated baseline from the packet instead. State what would change your conclusion. The exercise does not require agreeing with a dated status after newer activation evidence appears.

## Completion evidence

Keep original predictions, source observations, classifications and limits in `status-investigation.md`. Do not copy the source register as if it were your fresh investigation. Prerequisites: §0.3.1–2 for document reading/revisions, §0.3.4 for the two axes, §0.3.5 for the investigation method, and §0.3.6–7 plus the packet for baseline and access-failure handling.
