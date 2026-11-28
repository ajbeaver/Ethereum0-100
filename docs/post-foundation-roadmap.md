# Post-foundation learning roadmap

This separate advanced study route is not an additional requirement for Modules 01–10. Its implementation is outside the current course phase. Start after the local Lab Escrow capstone and targeted remediation. Use the [capability register](ethereum-status-register.md) for status checked 2026-11-27 and the [integration proposal](modern-ethereum-curriculum-plan.md) for Module 00. Topic selection below is a curricular recommendation; it is not a claim that every listed architecture is deployed or every learner is ready to contribute code immediately.

## Common bridge before specialization

Demonstrate that you can explain and reproduce execution, receipt/state reconciliation, authorization tests, persistent indexing and recovery. Then take explicit bridges in the areas your route needs:

- **Cryptography:** binary/hex and modular arithmetic; probability and computational assumptions; hashes, signatures and commitments; Merkle proofs; what a proof establishes and what it leaves unproved. Later add elliptic curves, pairings, polynomial commitments and proof systems. Use reviewed libraries; toy mathematics is not production cryptography.
- **Distributed systems:** safety versus liveness, partial failures, network delays, fork choice, finality, peer-to-peer communication and synchronization. Understand assumptions before evaluating consensus proposals.
- **Software contribution:** Git branches/diffs, reproducible builds, tests/CI, licenses, issue/PR etiquette, contribution/security policies, and versioned specifications. Introduce the language and build tools of the selected project explicitly; Solidity/Python familiarity does not imply Go, Rust or consensus-spec fluency.
- **Research practice:** reproduce a small claim, distinguish model/simulation/measurement, retain versions and inputs, compare competing explanations, and document uncertainty. A compelling proposal is not deployment evidence.

Read-only study and local/devnet experiments should come before public-network operations. No route requires putting real assets at risk or publicly posting unreviewed security findings.

## Route A — Advanced application and wallet development

Prerequisites: core 02–07 and 09, plus hashing/signature/domain-separation bridge. Study typed signing, replay prevention, smart-contract signature validation, recovery and delegation authority. Compare deployed EIP-7702 with ERC-4337 infrastructure, keeping proposed frame transactions separately labeled. Add account validation, fee sponsorship, bundler/EntryPoint/paymaster boundaries and wallet simulation UX before implementing a local prototype. Use [EIP-712](https://eips.ethereum.org/EIPS/eip-712), [EIP-7702](https://eips.ethereum.org/EIPS/eip-7702) and [ERC-4337](https://eips.ethereum.org/EIPS/eip-4337) as starting specifications.

Then study dependency upgrades/proxies, storage compatibility, signature lifecycle, token integration edge cases and application-specific interoperability. Do not retroactively add these to Lab Escrow. Choose a supported reference implementation and verify its version, tests and audit assumptions during task design rather than issuing a generic “use account abstraction” assignment.

Evidence milestone: implement a separate local authorization experiment with negative tests for wrong domain/nonce/caller, replay, revoked or changed delegation and service failure where relevant. Explain the supported account model and what an audit would still need. Contribution entry: a local documentation clarification or test case tied to a specification requirement; submit only after review and checking project guidance.

## Route B — Infrastructure, clients and rollup operations

Prerequisites: core 01–02, 08–10; distributed-systems bridge; basic Linux service operations, networking, storage and observability. First run a paired execution/consensus environment on a supported test setup. Teach checkpoint/sync trust, client releases, API authentication/exposure, resource planning, log interpretation, backups and upgrade rehearsal. Node operation and validator signing are separate skills; teach slashing protection, key custody and failure recovery before any validator experiment.

Use the [client architecture documentation](https://ethereum.org/developers/docs/nodes-and-clients/), [execution APIs](https://github.com/ethereum/execution-apis), [consensus specs](https://github.com/ethereum/consensus-specs) and a selected client's own release/operator documentation. Teach how to select compatible versions and a test network at the time of the lab; do not hard-code a supposedly permanent public testnet or universal hardware requirement.

Next compare rollup execution, sequencing, settlement, data availability, proofs/disputes, bridge state and upgrade authority using that rollup's official versioned specifications. Add blobs/PeerDAS, provider retention and failure observability. Treat currently proposed ePBS and block-level access lists as separate study until activation is corroborated.

Evidence milestone: reproducible test-environment runbook with injected endpoint loss/stale head, recovery evidence and clearly bounded safety claims; a documented rollup trust/exit map. Contribution entry: improve an operator doc, reproduce an issue, or add an API/spec conformance test before changing consensus-critical client code.

## Route C — Security engineering and assurance

Prerequisites: all core security/accounting work plus attacker models, signature/replay concepts and stronger testing practice. Deepen manual review, stateful fuzzing, differential testing, static analysis and formal specification. Teach what each method can and cannot establish, and how to validate a tool finding before reporting it. Add wallet/delegation, upgrade/admin, oracle, bridge and economic/MEV threat models in separate case studies with their required mechanisms taught first.

Study a historical incident for root cause, assumptions, exploit preconditions, remediation tradeoffs and regression tests. Do not stop at copying an exploit. Use local reproductions with reviewed inputs; teach responsible disclosure from the selected project's security policy before asking for a report. Real protocol vulnerabilities should not be published as ordinary coursework.

Evidence milestone: a bounded review of a small unfamiliar component with scope, invariants, findings, local reproduction/tests and remaining uncertainties. A passing milestone is not an audit credential. Contribution entry: a privately reviewed regression test, precise false-positive analysis or disclosure draft; public submission is optional and separate from learning completion.

## Route D — Protocol development and emerging research

Prerequisites: cryptography and distributed-systems bridges, specification navigation, relevant implementation language, and reproducible experimental methods. Begin with stable rules: trace a selected state transition in the [execution specification](https://github.com/ethereum/execution-specs) or a selected consensus transition in a released [consensus specification](https://github.com/ethereum/consensus-specs). Run an existing test before changing it. Teach test-vector formats and fork configuration before asking for new cases.

Then choose one research sequence, rather than treating the entire roadmap as one assignment:

| Sequence | Additional prerequisites to teach | Investigation and evidence milestone |
|---|---|---|
| L1 execution scaling and block construction | State dependencies, resource accounting, proposer/builder incentives and relay trust | Compare proposed ePBS/BAL rules with current architecture; reproduce a narrow claim or propose a conformance test, explicitly labeling planned behavior |
| Data availability and proof systems | Erasure coding, sampling probability, commitments/KZG and setup assumptions | Explain deployed PeerDAS from its spec; evaluate one data-unavailability assumption or test vector. Distinguish availability, validity and durable retention |
| Faster finality and censorship resistance | Fork-choice/finality details, validator incentives, message complexity | Compare one proposed mechanism against current rules, state the fault/network model and quantify a small tradeoff; no claim of production adoption |
| Stateless verification and retention | State trees, witnesses, authenticated data, database lifecycle | Separate current-state verification, historical retention and state expiry. Trace a witness or retention failure with a clearly bounded prototype |
| Privacy and post-quantum migration | Proof-system properties; signature/commitment security assumptions and migration constraints | Compare candidate constructions, costs and unresolved assumptions. A validity proof is not automatically privacy; a trusted setup is not quantum resistance |

Research entry points: [active research directory](https://ethereum.org/community/research/), the primary discussions linked from the relevant EIP, and the dated roadmap sources in the register. Learn to follow an author argument through revisions, tests and meeting records without assuming a forum post or merged experimental branch is an adopted network rule.

Contribution milestone: a reproducible spec discrepancy, independently checked test vector, benchmark with explicit conditions or small reviewed documentation/test PR. Novel consensus changes and cryptographic implementations require additional expert review. Useful work can begin with documentation and tests long before proposing a new protocol.

## Choosing and maintaining a route

Select one route based on the component you want to understand and the evidence you want to produce. Return to the prerequisite bridge whenever a task depends on an unfamiliar mechanism. Progress is measured by defensible artifacts and explanations rather than elapsed time, topic counts or public contribution volume.

At every research milestone record whether the studied mechanism is deployed, a standard/practice, planned or experimental, and on which network/version. Recheck the status register before creating a lab. Keep completed core work intact so new experiments do not silently change the guarantees of the original capstone.
