# Module 04 — Final Assessment

**Scope:** Lessons 4.1–4.3\
**Total:** 100 points

Prerequisites: complete all three lessons and exercises; work in new independent project directories on disposable local Anvil. Preserve the standard compiler/target and separate textbook examples from submitted implementations. No Forge test-library knowledge is assumed until Module 05. Record predictions before experiments. Keep written reasoning in `assessment-answers.md`; save each assignment's source/configuration/evidence in its specified location. No answer-length or study-time limit applies.

## Part A — Knowledge assessment (30 points)

Choose one answer per question and justify it. Each is worth 3 points: 1 for the correct option and 2 for a mechanism/evidence explanation. A bare option earns at most 1. The section pointers in the coverage report identify remediation; no answer key is provided.

**1.** What identifies an ordinary event signature?

A. A four-byte calldata selector\
B. A 32-byte topic-zero hash\
C. The sender nonce\
D. The gas limit

**2.** Where is a non-indexed uint256 normally encoded?

A. Receipt status\
B. Event data\
C. Block number\
D. Transaction nonce

**3.** Can a Solidity contract query its historical receipt logs as storage?

A. Yes, with a getter\
B. Yes, with a mapping\
C. Yes, within one block\
D. No

**4.** What is an ordinary payable call’s attached ETH visible as?

A. `tx.origin`\
B. `msg.value`\
C. `block.number`\
D. `gasleft()`

**5.** How does a failed low-level `call` report failure to its caller?

A. Boolean false\
B. A guaranteed caller revert\
C. A nonce reset\
D. A new receipt

**6.** Why separate obligations from address balance?

A. Account balances are private\
B. Obligations can identify payees and forced ETH can create surplus\
C. All ETH immediately burns\
D. Balance always equals the most recent deposit

**7.** Which combination yields a unique boundary outcome?

A. Release < deadline and refund >= deadline\
B. Release <= deadline and refund >= deadline\
C. Release > deadline and refund < deadline\
D. Release at all times and refund at all times

**8.** What should a released record do on a second release?

A. Credit again\
B. Change its payer\
C. Reject\
D. Reset to Missing

**9.** Which variable supplies execution block time?

A. `msg.value`\
B. `block.timestamp`\
C. `tx.origin`\
D. `block.chainid`

**10.** What does the Active state alone authorize?

A. Any caller to settle\
B. The caller to skip deadline checks\
C. No actor without the additional guards\
D. The RPC endpoint to change payer

## Part B — Independent practice (50 points)

### Assignment 1 — Events and receipts (10 points)

In a new `assignment01/`, implement `StatusFeed` emitting two differently named events for the same ID, with documented indexed/non-indexed fields. Produce both successful receipts and a bounded raw `eth_getLogs` query selecting only one signature at the intended emitter. Decode the selected record and explain why the filter excludes the other. Prerequisites: §4.1.1–4/6. Source declaration and schema are part of the submission, not supplied implementation.

### Assignment 2 — Payable calls (15 points)

In a new `assignment02/`, implement `SharedCredits` with positive per-caller deposits and positive partial withdrawals to a supplied nonzero recipient. Require amount not greater than caller credit; preserve the unspent remainder, apply effects before payment and revert on failure. Demonstrate exact withdrawal, partial withdrawal and an overdraft rejection across two independent user credits. Verify the uninvolved user's credit stays unchanged and distinguish principal from sender gas fees. Prerequisites: §4.2.1–5, including the partial-withdrawal rule; Module 03 mapping/checked arithmetic.

### Assignment 3 — State machines (25 points)

In a new `assignment03/`, implement nonpayable `TimedApproval` with a requester, a distinct nonzero reviewer, a numeric record and deadline. Only reviewer may approve before deadline; only requester may expire at or after it. Terminal actions cannot repeat. Emit distinct success events; retain/query terminal state. Demonstrate permitted paths and wrong actor/state/time rejection, including exact boundary evidence from Anvil. Use separate instances or Ready-state snapshots rather than recycling a terminal record for every case. Prerequisites: §4.3.1–6, Module 03 explicit roles and §4.1 events. No ETH accounting is required.

## Part C — Design reasoning (20 points)

Answer in your own words. Each question is worth 10 points.

1. How would you design an event so an indexer can answer which participant created a deposit?
2. Describe how one rejecting recipient could affect a batch push payout and how per-user withdrawal changes that failure.

Prerequisite check: C1 applies §4.1.2/6 (historical fields, emitter and actor meaning); C2 applies §4.2.4–5 (rollback, per-user pull withdrawal and failure isolation).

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
