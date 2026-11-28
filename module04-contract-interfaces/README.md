# Module 04 — Contract Interfaces

**Course:** Ethereum 0–100, Edition 1\
**Prerequisite:** [Solidity Foundations](../module03-solidity-foundations/README.md)

## Purpose

Connect contracts to users and observers. Learn what logs reveal, what payable calls transfer, and how state machines enforce authorization.

## Learning objectives

1. Read an event from a transaction receipt.
2. Trace ETH into and out of a contract.
3. Specify allowed transitions with guards and observable effects.

## Chapters

| Lesson | Textbook | Exercise specification |
|---|---|---|
| 4.1 | [Events and receipts](lesson01-events-and-receipts.md) | [Exercise](exercises/lesson01/lesson01.md) |
| 4.2 | [Payable calls](lesson02-payable-calls.md) | [Exercise](exercises/lesson02/lesson02.md) |
| 4.3 | [State machines](lesson03-state-machines.md) | [Exercise](exercises/lesson03/lesson03.md) |

## Study method and prerequisites

Follow the lessons in order. Each assumes the earlier module but teaches its new Ethereum-specific mechanism before assigning independent work. Use the configuration and local-node starting state in each chapter. Keep textbook demo projects separate from your submissions; never overwrite an existing directory to follow a command. No arbitrary chapter/answer-length or study-time limit applies.

## Workflow

1. Read the textbook chapter.
2. Predict before you run the example.
3. Complete the exercise from its written requirements and save your evidence.
4. Review your answers and repeat any experiment you cannot explain.
5. Submit the [100-point assessment](assessment.md) after all three lessons.

## Lab Escrow connection

Design a payable escrow interface and the events its indexer will consume.

The [coverage and validation report](../docs/coverage-modules02-04.md) maps every exercise/assessment requirement to its teaching section and records the author-run disposable checks. Actual understanding still requires your independent implementation and explanation.

**Status:** Not started

**Next module:** [Testing and Debugging](../module05-testing-and-debugging/README.md)
