# Exercise 3.1 — Contracts and deployment

**Textbook:** [Contracts and deployment](../../lesson01-contracts-and-deployment.md)

## Readiness and starting state

Complete Lesson 3.1 and Module 02. Use a new independent project directory; never overwrite `counter-demo` or existing coursework. Standard compiler 0.8.30/Cancun configuration and fresh loopback Anvil apply.

## A — Predict

Two Counter instances begin at 7 and 20; only the second is incremented. Predict getters and whether runtime bytes necessarily differ. State the simple-storage-constructor assumption rather than generalizing to immutable-bearing code.

## B — Implement a new interface

Create `src/Meter.sol` in your project. A constructor accepts the starting `uint256` reading, `reading()` exposes it, and `increase(uint256 delta)` adds a supplied delta. Implement it yourself. Deploy two instances with different starts; change only one and demonstrate independent state through getters/receipts. Retain configuration, source revision, tool versions, constructor inputs and chain/deployment/block evidence. Compare source, creation/runtime artifacts and actual runtime observations.

## C — Design evidence

Explain which records reproduce a deployment and distinguish two instances of one source. Include what becomes stale after a local reset and why recompiling does not update an old address.

## Submission and prerequisite check

Save source/configuration in your new project and predictions, commands, observations/design in `lesson01-answers.md` beside this specification. §3.1.1–4 teaches artifacts, syntax, project and versions; §3.1.5 demonstrates build/deploy/getter/send; §3.1.6 teaches evidence/instance separation. No library or answer implementation is supplied.

**Status:** Not submitted
