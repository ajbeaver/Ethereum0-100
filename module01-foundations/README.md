# Module 01 — Foundations

**Course:** Ethereum 0–100, Edition 1\
**Prerequisites:** [Module 00 — Orientation](../module00-orientation/README.md) and [Local setup](../setup.md)

## Purpose

Build a mental model of Ethereum as a replicated state machine. Observe accounts, transactions, and blocks on a disposable local chain before introducing Solidity.

## Learning objectives

1. Explain what an Ethereum state transition changes.
2. Trace an ETH transfer from request to receipt.
3. Explain the difference between inclusion, canonicality, depth and finality.
4. Reconcile value and actual execution fees in integer wei, including failure reasoning.
5. Preserve run/block evidence and reason safely about resets and uncertain retries.
6. Explain block formation, compare controlled pending/manual mining and nonce-constrained order, and map a real mainnet beacon slot/proposer to execution evidence.

## Chapters

| Lesson | Textbook | Exercise specification |
|---|---|---|
| 1.1 | [State and accounts](lesson01-state-and-accounts.md) | [Exercise](exercises/lesson01/lesson01.md) |
| 1.2 | [Transactions and gas](lesson02-transactions-and-gas.md) | [Exercise](exercises/lesson02/lesson02.md) |
| 1.3 | [Blocks and finality](lesson03-blocks-and-finality.md) | [Exercise](exercises/lesson03/lesson03.md) |

## Workflow

1. Read the textbook chapter.
2. Predict before you run the example.
3. Complete the exercise from its written requirements and save your evidence.
4. Review your answers and repeat any experiment you cannot explain.
5. Submit the [100-point assessment](assessment.md) after all three lessons.

## Lab Escrow connection

Describe the chain state that holds Lab Escrow’s ETH and identify the transactions that can change it.

Allow multiple study sessions. No cryptographic implementation, Solidity or deployment experience is assumed; the lessons teach the account, execution and consensus vocabulary required by their tasks. Each exercise names its instructional prerequisites.

**Previous:** [Orientation](../module00-orientation/README.md)

**Status:** Not started

**Next module:** [RPC and ABI](../module02-rpc-and-abi/README.md)
