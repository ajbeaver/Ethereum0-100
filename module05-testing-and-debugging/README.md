# Module 05 — Testing and Debugging

**Course:** Ethereum 0–100, Edition 1\
**Prerequisite:** [Contract Interfaces](../module04-contract-interfaces/README.md)

## Purpose

Turn execution assumptions into tests. Learn how to isolate actors, compare traces, and exercise a family of inputs.

## Learning objectives

1. Write isolated Forge tests for success and rejection.
2. Read a call tree and identify the first relevant failure.
3. Use bounded fuzz inputs and targeted stateful handlers with independent models.
4. Distinguish unit/integration scope, counterexamples, coverage and the limits of passing tests.

## Chapters

| Lesson | Textbook | Exercise specification |
|---|---|---|
| 5.1 | [Unit tests](lesson01-unit-tests.md) | [Exercise](exercises/lesson01/lesson01.md) |
| 5.2 | [Traces and revert data](lesson02-traces-and-revert-data.md) | [Exercise](exercises/lesson02/lesson02.md) |
| 5.3 | [Fuzzing and invariants](lesson03-fuzzing-and-invariants.md) | [Exercise](exercises/lesson03/lesson03.md) |

## Workflow

1. Read the textbook chapter.
2. Predict before you run the example.
3. Complete the exercise from its written requirements and save your evidence.
4. Review your answers and repeat any experiment you cannot explain.
5. Submit the [100-point assessment](assessment.md) after all three lessons.

## Lab Escrow connection

Define the tests that will gate Lab Escrow’s release, refund, and withdrawal paths.

## How to work independently

Read each chapter and run its separate textbook demonstration before opening the independent exercise. Record predictions first, retain actual output and explain discrepancies. Keep exercise implementations separate from demonstration projects and preserve earlier coursework. There is no time or answer-length cap. The assessment retains the 100-point scheme and states the prerequisite for each task.

The [coverage and validation report](../docs/coverage-modules05-07.md) maps every exercise/assessment requirement to taught sections and records the local checks. Demonstration source belongs in the textbook; no completed student submissions are supplied.

**Status:** Not started

**Next module:** [Smart Contract Security](../module06-smart-contract-security/README.md)
