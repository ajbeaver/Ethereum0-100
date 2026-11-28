# Module 10 — Lab Escrow Capstone

**Course:** Ethereum 0–100, Edition 1

**Prerequisite:** [Networks and Operations](../module09-networks-and-operations/README.md). Complete Modules 03–09; keep the capstone in a new project and preserve earlier coursework.

## Purpose

Integrate a narrow single-chain native-ETH contract, tests, deployment identity, standard-library event indexer and operational handoff. The course specifies behavior and architecture; the learner writes the implementation.

## Learning objectives

1. Translate state/authority/event requirements into independently tested code.
2. Preserve per-owner obligations and solvency across payout/callback failure.
3. Reconstruct canonical evidence atomically and reconcile at one block.
4. Demonstrate clean-room operation, suffix recovery and stale-deployment refusal with honest security limits.

## Chapters

| Lesson | Textbook | Independent exercise |
|---|---|---|
| 10.1 | [Escrow specification and implementation checkpoints](lesson01-escrow-contract-specification.md) | [Exercise](exercises/lesson01/lesson01.md) |
| 10.2 | [Indexer and reconciliation checkpoints](lesson02-indexer-and-reconciliation.md) | [Exercise](exercises/lesson02/lesson02.md) |
| 10.3 | [Verification and handoff checkpoints](lesson03-final-verification-and-handoff.md) | [Exercise](exercises/lesson03/lesson03.md) |

## Study and evidence workflow

Read the conceptual explanation and worked example before predicting and completing the independent task. Keep source observations, expected results and conclusions separate. Each exercise names prerequisites and artifacts; there is no arbitrary time or answer-length cap. Do not copy teaching output as evidence from your run.

Complete the [100-point assessment](assessment.md) after all three exercises. Keep learner code/answers beside their specification in a private project; only course specifications are public. The coverage and actual checks are recorded in the [Modules 08–10 validation report](../docs/coverage-modules08-10.md).

## Lab Escrow checkpoint

Deliver a tested local escrow and a verifiable event projection; do not call it production audited.

**Previous:** [Networks and Operations](../module09-networks-and-operations/README.md)

**After the core:** [Post-foundation roadmap](../docs/post-foundation-roadmap.md)

**Status:** Not started
