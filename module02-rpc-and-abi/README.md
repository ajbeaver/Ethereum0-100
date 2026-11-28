# Module 02 — RPC and ABI

**Course:** Ethereum 0–100, Edition 1\
**Prerequisite:** [Foundations](../module01-foundations/README.md)

## Purpose

Follow the boundary between an application and an Ethereum node. Read raw RPC results, distinguish simulation from broadcast, and encode contract call data.

## Learning objectives

1. Read a JSON-RPC request and interpret its response.
2. Distinguish a simulated message call from a broadcast transaction.
3. Encode a function call from its canonical signature and arguments.

## Chapters

| Lesson | Textbook | Exercise specification |
|---|---|---|
| 2.1 | [JSON-RPC requests](lesson01-json-rpc-requests.md) | [Exercise](exercises/lesson01/lesson01.md) |
| 2.2 | [Calls and simulation](lesson02-calls-and-simulation.md) | [Exercise](exercises/lesson02/lesson02.md) |
| 2.3 | [ABI and calldata](lesson03-abi-and-calldata.md) | [Exercise](exercises/lesson03/lesson03.md) |

## Study method and prerequisites

Follow the lessons in order. Each assumes the earlier module but teaches its new Ethereum-specific mechanism before assigning independent work. Use the configuration and local-node starting state in each chapter. Keep textbook demo projects separate from your submissions; never overwrite an existing directory to follow a command. No arbitrary chapter/answer-length or study-time limit applies.

## Workflow

1. Read the textbook chapter.
2. Predict before you run the example.
3. Complete the exercise from its written requirements and save your evidence.
4. Review your answers and repeat any experiment you cannot explain.
5. Submit the [100-point assessment](assessment.md) after all three lessons.

## Lab Escrow connection

Establish how the indexer reads chain evidence and how a client builds contract calls.

The [coverage and validation report](../docs/coverage-modules02-04.md) maps every exercise/assessment requirement to its teaching section and records the author-run disposable checks. Actual understanding still requires your independent implementation and explanation.

**Status:** Not started

**Next module:** [Solidity Foundations](../module03-solidity-foundations/README.md)
