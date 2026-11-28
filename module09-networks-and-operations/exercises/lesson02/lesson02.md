# Exercise 9.2 — Separate inclusion, production roles and bridge completion

**Textbook:** [Separate inclusion, production roles and bridge completion](../../lesson02-layer-2-and-bridge-semantics.md)

## Prerequisites

Complete Lesson 9.2 and Module 01's real-block evidence method. All work is read-only or synthetic; no paid endpoint, validator infrastructure or live bridge transfer is required.

## A — Predict

A UI has a successful L2 withdrawal-initiation receipt but no destination claim evidence. Predict what it may label successful, what remains pending/unverified, and why familiar EVM bytecode does not establish identical finality/fee rules on both networks.

## B — Interpret the supplied scenario

Create `bridge-state.md` from synthetic evidence: source receipt success at L2 block 50, message registered at L1 block 180, eligibility at L1 block 210 under the fixture's stated rules, and no destination claim receipt. Define distinct states and evidence for each. Add a branch where the source becomes noncanonical before registration; do not infer what a real bridge would do without its specific rules.

## C — Investigate real architecture evidence

Using §9.2.3 and the mainnet case from Module 01, produce `block-production.md`: identify which observed fields concern transaction order, gas/base fee, execution block/hash, slot and proposer. Separate execution and consensus sources. Explain why an ordinary receipt does not prove builder/relay provenance and why a pending pool is a local view. Read the Beacon API block/header/finality endpoint schemas only to identify the fields needed to join execution and consensus evidence; no algorithm implementation is assigned.

If live sources fail, use the captured Module 01 case or schema analysis and label current state unverified. Retain URL/revision/check date and the exact field/section used. State the consulted production-vs-proposed ePBS distinction, checking the two primary references in §9.2.2; do not infer adoption from Last Call.

## Submission

Save both documents and `lesson02-answers.md`. Explain why single-chain escrow cannot treat bridge withdrawal as one ordinary ETH transfer. Prerequisites: §9.2.1–3 production roles/evidence, §9.2.4 L2 differences and §9.2.5 bridge method. No generic chain ranking or advanced MEV economics is required.

**Status:** Not submitted
