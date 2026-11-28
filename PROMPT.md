# Ethereum 0–100 — Comprehensive Curriculum Rewrite

## Objective

Perform a comprehensive instructional rewrite of Ethereum 0–100.

Use the revised Modules 00–01 as the instructional baseline, then apply that standard consistently across Modules 02–10.

Include the additional block-formation requirements described below.

**This is an implementation assignment, not another planning exercise.**

You are authorized to modify textbook lessons, exercise specifications, assessments, module READMEs, navigation, and related instructional documentation.

Do not stop after producing an audit or implementation plan. Complete the rewrite, validate it, and publish the changes through the repository's normal development workflow.

## Learner profile

The intended learner:

- Has a working conceptual understanding of Ethereum.
- Is comfortable with terminals, Linux, networking, and general systems thinking.
- Has some exposure to Solidity and Foundry but is still developing independent engineering competence.
- Does not necessarily understand Ethereum cryptography, transaction execution, protocol internals, account models, or smart-contract security.
- Wants to become capable of designing, implementing, testing, securing, and operating modern Ethereum systems.

Do not confuse technical familiarity with Ethereum-specific expertise.

The learner should develop the ability to evaluate systems independently, recognize security assumptions, understand tradeoffs, and contribute to Ethereum's wider development ecosystem.

## First — Inspect the existing instructional standard

Read the current Modules 00–01, the instructional audit, modern Ethereum curriculum plan, Ethereum status register, and post-foundation roadmap.

Treat them as starting points, not unquestionable requirements.

Inspect their actual implementation and identify the qualities worth preserving.

Use these lessons to establish a consistent instructional standard for Modules 02–10.

Do not blindly reproduce weaknesses from the earlier material.

## Instructional standard

Every lesson must provide sufficient depth to teach the underlying concepts independently.

Include, as appropriate:

1. Explicit prerequisites and learning objectives.
2. Clear conceptual explanations before specialized terminology.
3. Thorough technical explanations of how and why mechanisms work.
4. Worked examples with annotated commands, source code, inputs, and representative outputs.
5. Interpretation of observations, including what the evidence cannot establish.
6. Relevant security assumptions, operational implications, and failure modes.
7. Common misconceptions and troubleshooting.
8. Knowledge checks and a connection to the wider Ethereum ecosystem.
9. Independent exercises that apply the concepts without reproducing completed examples.

These sections should support the subject matter rather than become repetitive boilerplate.

Do not impose arbitrary chapter lengths or study-time limits.

A difficult subject should receive the instructional depth it requires.

## Exercise and assessment requirements

Every required exercise operation must have an identifiable instructional prerequisite.

Maintain a requirement-to-instruction coverage map for all exercises and assessments.

If an exercise requires an untaught concept, do one of the following:

- Teach the concept first.
- Assign bounded research with a specific authoritative reference and clear research objective.
- Move the requirement to a later lesson.

Do not require students to discover undocumented prerequisites through trial and error.

Preserve independent reasoning and implementation challenges.

Continue separating textbook demonstrations from exercise specifications and student-created artifacts.

Do not add completed exercise submissions or answer keys to the learner-facing course.

Preserve the module assessments and their scoring system unless a specific change is justified.

---

## Module-specific implementation requirements

### Module 00 — Ethereum Orientation

Preserve the introductory orientation to Ethereum's history, architecture, ecosystem, and development process.

Expand its coverage to include modern block-production architecture.

Teach the responsibilities and interactions of:

- Transaction pools and execution clients.
- Consensus clients and validators.
- Block proposers and specialized builders.
- Relays and proposer-builder separation.

Explain how these components participate in transaction inclusion and block production, while distinguishing protocol requirements from infrastructure or market practices.

Introduce the major historical architectural changes that led to Ethereum's current design.

Proof-of-work mining should be covered briefly as historical context for The Merge, not as Ethereum's current operating model.

Introduce maximal extractable value (MEV), transaction-ordering incentives, and the reasons block construction matters for security and censorship resistance.

Keep the explanations approachable. Detailed consensus algorithms and advanced economics belong in later material.

### Module 01 — Ethereum Foundations

Retain the revised instructional structure of Modules 01's existing lessons, but expand Lesson 1.3 to explicitly teach block formation.

Students must understand the progression from:

1. Transaction construction and signing.
2. Submission and transaction-pool handling.
3. Transaction selection and ordered execution.
4. Execution payload and block formation.
5. Block proposal and network verification.
6. Canonical chain selection and eventual finality.

Explain the relationship between execution-layer blocks and consensus-layer slots and proposals.

Distinguish inclusion, canonicality, and finality.

Explain how sender nonces constrain ordering and why transaction execution order can change application outcomes.

#### Required Anvil practical work

Include guided demonstrations and independent exercises covering:

- Manual mining with automatic block production disabled.
- Submission and inspection of pending transactions.
- Explicit block production.
- Inspection of block headers, transactions, hashes, receipts, and gas usage.
- Sender nonces and transaction-order constraints.
- Comparison of transaction ordering under controlled conditions.

Use fresh, disposable local Anvil environments.

Document commands, starting conditions, expected observations, and version-specific behavior.

Explicitly distinguish what Anvil simulates from what requires an actual proof-of-stake network.

Anvil must not be presented as reproducing distributed validator coordination, Ethereum finality, or real proposer-builder markets.

#### Real Ethereum block investigation

Include a guided, read-only investigation of an actual Ethereum mainnet block.

Teach students how to identify and interpret relevant evidence such as:

- Slot and execution block number.
- Block proposer.
- Transaction ordering and gas usage.
- Execution payload information.
- Fee-related data.
- Evidence of inclusion, canonicality, and finality.

Use publicly accessible data sources and document their limitations.

Explain which data can be obtained from execution RPC endpoints and which requires consensus-layer APIs or other sources.

Do not require a funded wallet, public transaction, paid service, or validator infrastructure.

Update Lesson 1.3's exercises, prerequisites, and Module 01 assessment to cover the new objectives.

### Module 02 — RPC and ABI

Expand JSON-RPC fundamentals, request structure, transport versus protocol errors, byte and integer encoding, pinned state reads, simulation, function selectors, and ABI encoding.

Teach students how to locate and interpret authoritative RPC and ABI specifications.

Provide complete request/response demonstrations before requiring independent RPC construction.

Explain the security and trust assumptions associated with RPC providers.

### Module 03 — Solidity Foundations

Teach Solidity syntax and semantics progressively.

Develop an accurate mental model of compilation, creation code, runtime code, deployment, storage, memory, calldata, constructors, and account authorization.

Explain the relationships between Solidity compiler versions, target EVM versions, and activated network capabilities.

Correct existing structural and editorial defects.

Ensure students can explain their implementations rather than merely reproduce syntax.

### Module 04 — Contract Interfaces

Provide complete demonstrations of events, indexed topics, receipts, payable methods, receive/fallback behavior, external calls, and contract state machines.

Teach callback execution and rollback clearly before asking students to build complex recipient fixtures.

Explain Anvil timestamp and block controls before assigning timestamp manipulation.

Connect interface design to real-world indexing and security requirements.

### Module 05 — Testing and Debugging

Teach the complete Foundry testing workflow.

Demonstrate test isolation, fixture construction, actor simulation, expected reverts, traces, fuzzing, and invariants.

Distinguish unit tests, integration tests, property testing, and invariant testing.

Explain the limits of passing tests and the importance of independent expectations.

Include reproducible debugging demonstrations and meaningful negative tests.

### Module 06 — Smart Contract Security

Substantially deepen the instructional material.

Teach threat modeling, authorization, reentrancy, callback execution, accounting, denial of service, and failure isolation.

Trace attacks step by step before assigning independent reproduction.

Connect vulnerabilities to violated assumptions and invariants rather than presenting isolated exploit patterns.

Include responsible disclosure, the limitations of automated auditing, and the importance of independent review.

Expand transaction-ordering security concepts where relevant, including front-running, transaction ordering dependence, and MEV-related threats.

Do not turn advanced block-building or MEV research into a prerequisite for fundamental contract security exercises.

Preserve practical security challenges while ensuring students have the knowledge needed to complete them.

### Module 07 — Tokens and Composition

Teach ERC-20 and ERC-721 interfaces through authoritative specifications and observable implementations.

Explain approval authority, token accounting, safe transfers, receiver callbacks, and nonstandard token behavior.

Introduce established libraries and explain what they guarantee and what they do not.

Cover external dependencies, upgradeable contracts, oracles, and trust boundaries.

Distinguish simplified teaching fixtures from production-compliant implementations.

### Module 08 — Off-chain Indexing

Provide a thorough progression from raw Ethereum logs to decoded events, persistent journals, derived projections, and recovery mechanisms.

Introduce necessary Python and SQLite concepts explicitly or reference specific prior Python-course prerequisites.

Demonstrate transaction boundaries, idempotency, replay ordering, checkpointing, and reorganization recovery.

Explain the distinction between chain evidence and derived application state.

Connect block identity, canonicality, and transaction ordering to the indexer's reliability requirements.

Preserve the existing standard-library-first approach unless an additional dependency is demonstrably justified.

### Module 09 — Networks and Operations

Expand Ethereum network architecture, execution and consensus clients, deployment identity, signing boundaries, transaction operations, Layer 2 systems, rollups, bridges, data availability, and finality assumptions.

Deepen the block-production material introduced in Modules 00–01.

Cover:

- Validator responsibilities and block proposal.
- Execution payload construction and verification.
- Transaction pools and inclusion policies.
- Proposer-builder relationships and relay trust boundaries.
- Transaction ordering, MEV, and censorship-resistance considerations.
- Differences between Ethereum L1 block production and L2 sequencing.
- Operational monitoring and failure scenarios.

Explain how these mechanisms have evolved and distinguish deployed protocol capabilities from proposed upgrades.

Add guided investigations using real, publicly accessible Ethereum specifications or read-only blockchain data.

Distinguish Anvil simulations from production consensus behavior.

Teach safe deployment verification, transaction recovery, operator runbooks, and monitoring principles.

### Module 10 — Lab Escrow Capstone

Preserve Lab Escrow as the integrated capstone.

Restructure its instruction into meaningful implementation checkpoints covering the contract, tests, security invariants, event indexer, deployment manifest, recovery, reconciliation, and operational handoff.

Ensure every capstone requirement can be traced to concepts already taught.

Provide architectural guidance without generating the student's complete implementation.

Require reproducible testing, explicit assumptions, and clear evidence of system behavior.

Explain how transaction ordering, block inclusion, and canonicality affect the reliability of the completed system.

Explain the limits of the finished capstone. Do not represent it as a production-audited financial application.

---

## Modern Ethereum integration

Implement the ecosystem context proposed in the modern Ethereum curriculum plan.

Each module should connect its concepts to relevant contemporary Ethereum architecture, tooling, standards, and development practices.

Teach how Ethereum evolves through specifications, implementations, research, testing, and community coordination.

Distinguish clearly between:

- Capabilities deployed on a specified network.
- Established standards and common engineering practices.
- Active proposals and planned upgrades.
- Experimental research.

Verify time-sensitive technical claims against current primary sources.

Record source revisions or verification dates where they matter.

Do not replace foundational instruction with speculative future technology.

Historical context should explain decisions that continue to affect modern systems.

## Cross-module dependency management

Review the entire course as one connected learning progression.

Track concepts, tools, fixtures, and project artifacts introduced in earlier modules.

Identify and resolve:

- Concepts used before they are taught.
- Missing or ambiguous setup requirements.
- Inconsistent command examples.
- Exercises that depend on nonexistent or unspecified files.
- Conflicting terminology or assumptions.
- Assessment requirements unsupported by textbook instruction.
- Unexplained transitions between Foundry, Anvil, Solidity, Python, and SQLite.
- Incorrect assumptions about modern Ethereum features.

Preserve compatibility with the revised Modules 00–01.

Do not silently overwrite the student's existing coursework.

## Implementation and validation

Execute the rewrite across Modules 02–10, including the required block-production changes in Modules 00–01.

You may organize internal work by module or use parallel workers, but maintain a single shared curriculum standard and perform a final cross-module integration review.

For each module:

- Update the textbook lessons.
- Revise the exercise specifications.
- Review and correct the assessment.
- Update navigation and prerequisite references.
- Validate examples and dependencies.

Where practical, execute commands, compile example contracts, run tests, and verify local Anvil behavior in disposable environments.

For block-production labs, verify manual mining behavior, transaction-pool observations, nonce ordering, and the commands used to inspect mined blocks.

When documenting real mainnet block observations, separate execution-layer evidence from consensus-layer information and record the sources used.

Validate Markdown structure, links, file references, and prerequisite coverage.

Do not treat successful command execution as proof of instructional quality.

## Deliverables

1. Fully revised instructional content across Modules 02–10, plus the authorized block-production additions to Modules 00–01.
2. Updated exercises and aligned module assessments.
3. Consistent navigation and prerequisite references.
4. A course-wide coverage and validation report.
5. A concise summary of changes, unresolved limitations, and deferred advanced topics.

Implement on a dedicated branch with reviewable commits and open one integrated pull request.

Do not modify, replace, or commit existing student submissions or personal exercise work.

Do not stop at a proposal or request broad reauthorization.

The implementation is explicitly authorized.

**The objective is a complete, coherent, approachable Ethereum engineering course—not simply longer Markdown files.**
