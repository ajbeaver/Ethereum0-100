# Module 03 — Final Assessment

**Scope:** Lessons 3.1–3.3\
**Total:** 100 points

Prerequisites: complete the three lessons and exercises with the standard0.8.30/Cancun project layout. Use new assignment directories; do not overwrite textbook demonstrations or learner exercises. Deploy on disposable local Anvil and retain the actual receipts. Record predictions before experiments. Keep written reasoning in `assessment-answers.md`; save each assignment's source/configuration/evidence in its specified location. No answer-length or study-time limit applies.

## Part A — Knowledge assessment (30 points)

Choose one answer per question and justify it. Each is worth 3 points: 1 for the correct option and 2 for a mechanism/evidence explanation. A bare option earns at most 1. The section pointers in the coverage report identify remediation; no answer key is provided.

**1.** When does a constructor execute?

A. On every getter call\
B. Once during creation\
C. On first ordinary transfer\
D. When the ABI is downloaded

**2.** What does successful initialization install?

A. Solidity source\
B. ABI JSON\
C. Runtime code\
D. A new RPC server

**3.** Where does a public state variable’s value persist?

A. Chain storage for that address\
B. The client’s terminal\
C. The compiler log\
D. The JSON-RPC request ID

**4.** What does a mapping return for an unwritten uint256 key with uint256 values?

A. A revert\
B. Zero\
C. A generated ID\
D. A random storage word

**5.** Which local reference can update a mapping struct in place?

A. A `storage` reference\
B. A copied `memory` struct\
C. ABI return bytes\
D. A calldata byte offset

**6.** What can enumerate a standard Solidity mapping by itself?

A. Its public getter\
B. Its key type\
C. Its length property\
D. No built-in iterator

**7.** Who does the callee see as `msg.sender` during an ordinary contract-to-contract call?

A. The original wallet\
B. The caller contract\
C. The block proposer\
D. The RPC operator

**8.** What unit does `msg.value` use?

A. ETH\
B. gwei\
C. wei\
D. gas

**9.** What happens to writes in a reverted top-level call?

A. They roll back\
B. They persist as pending writes\
C. They convert to logs\
D. Only the first write persists

**10.** Which function declaration can receive positive call value?

A. `external payable`\
B. `external view`\
C. `external pure`\
D. `external` with no payable modifier

## Part B — Independent practice (50 points)

### Assignment 1 — Contracts and deployment (10 points)

In a new `assignment01/` project, implement `StepCounter` with constructor arguments for starting count and a fixed step stored in state, a count getter and increment method. Deploy two instances with different steps; apply two increments each and show divergent results. Retain configuration, source/build identity, constructor inputs, deployment/address/block evidence and observed getters. Explain why initial state and runtime code are different artifacts; do not assume all contracts with different constructor inputs have identical runtime bytes. Prerequisites: §3.1.1–6, §3.2.1 arithmetic/domain.

### Assignment 2 — Types and storage (15 points)

In a new `assignment02/`, implement `TicketBook` with explicit Missing, Open and Closed states, increasing IDs, creation/closing/lookup, and a numeric amount retained after close. Reject a repeated close or unknown ID. Demonstrate missing versus closed, a valid zero-valued ticket, two independent IDs and unchanged second record when closing the first. No ETH is accepted. Specify/document your ABI. Prerequisites: §3.2.1–5 and the RecordDemo inspection/deployment method.

### Assignment 3 — Callers and errors (25 points)

In a new `assignment03/`, implement `TipJar` that records positive ETH contributions per immediate caller and an aggregate contributed total. Reject zero with a custom error. Show two contributions by one account, one by another, and unchanged per-caller/aggregate totals after a zero-value rejection. Identify whether the rejection is simulated, pre-broadcast or included; a terminal error alone is insufficient. Keep this jar local and add no withdrawal method. Prerequisites: §3.2 mappings/storage, §3.3.1–3 payable/value/checks and §3.3.5 failure stages.

## Part C — Design reasoning (20 points)

Answer in your own words. Each question is worth 10 points.

1. Explain how one contract artifact can correspond to multiple addresses with different state.
2. Why is a default enum value a useful part of a record schema?

Prerequisite check: C1 applies §3.1.1/5–6 (artifacts and per-address state); C2 applies §3.2.1–2/5 (defaults, explicit existence and terminal history).

## Grading

| Component | Points |
|---|---:|
| Knowledge assessment | 30 |
| Assignment 1 | 10 |
| Assignment 2 | 15 |
| Assignment 3 | 25 |
| Design reasoning | 20 |
| **Total** | **100** |

For each practical assignment, retain the course weighting: 60% for satisfying the explicitly listed behavior requirements, 30% for reproducible source/commands/starting-state and observed evidence, 10% for clear interpretation and limitations. Award partial credit per demonstrated behavior; a claimed observation without supporting output does not earn evidence credit. For each design answer, award 6 points for the correct mechanism and 4 for applying it to the scenario. Totals remain 30 knowledge + 50 practice + 20 design = 100. Correct unsafe category errors before proceeding, even when the numeric score passes.

**90–100:** Mastered\
**75–89:** Passed, with targeted review\
**Below 75:** Repeat the relevant lessons and reassess

**Status:** Not submitted
