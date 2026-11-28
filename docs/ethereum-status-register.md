# Ethereum capability and primary-source register

Curriculum evidence rechecked 2026-11-27, America/Chicago. Status is for Ethereum mainnet unless another scope is stated. This is an instructor source register, not a student exercise solution or a guarantee that another EVM chain has identical capabilities. See the [curriculum proposal](modern-ethereum-curriculum-plan.md).

The implemented [Module 00](../module00-orientation/README.md) uses this dated baseline. Its [assigned source packet](../module00-orientation/sources.md) contains fixed EIP/config revisions, bounded discussion passages and access-failure guidance. The 7702/7732 headers and production/planned upgrade distinctions were reconfirmed during implementation; no live-mainnet probe was performed.

## Classification method

Use separate fields for document maturity and actual deployment:

- **Production deployed:** supported by activation documentation and, where available, network configuration. Explain the mechanism in the core only to the depth the learning objective needs.
- **Established standard or practice:** an interface, specification or engineering convention; support depends on implementation/version/network. It need not be a consensus fork.
- **Active proposal or planned upgrade:** proposed or scheduled work, including testnet deployment. No mainnet capability may be inferred from a schedule, merged branch, EIP number or Final document label alone.
- **Experimental research:** questions and candidate architectures without a demonstrated production deployment for the claimed use. A roadmap mention is a research pointer, not a commitment.

These categories can overlap at different scopes: deployed contracts can implement a standard while its document evolves. Check the exact implementation and chain. “Common practice” is not a normative MUST. Status labels in this register report the consulted sources, not an independently measured chain state.

## Production-deployed capabilities

| Capability | Primary evidence inspected | Curriculum consequence |
|---|---|---|
| Proof-of-stake execution/consensus architecture | [Merge activation and scope](https://ethereum.org/roadmap/merge/), [EIP-3675](https://eips.ethereum.org/EIPS/eip-3675) | Current architecture in 00/1.3. Distinguish state execution from consensus; the Merge did not itself enable withdrawals |
| Type-2 execution fee market | [EIP-1559](https://eips.ethereum.org/EIPS/eip-1559), [London activation record](https://ethereum.org/ethereum-forks/#london) | Teach base fee, caps and actual execution fee in 1.2; legacy transaction formats remain relevant when observed, not as the default mental model |
| Blobs for rollup data | [Dencun](https://ethereum.org/roadmap/dencun/) and [EIP-4844](https://eips.ethereum.org/EIPS/eip-4844) | Teach execution/data-availability separation and temporary retention in 9.2. The EVM can access commitments, not read arbitrary blob contents as ordinary calldata |
| EOA code delegation | [Pectra activation](https://ethereum.org/roadmap/pectra/) reports May 7, 2025; [EIP-7702](https://eips.ethereum.org/EIPS/eip-7702) is Final | Name the exception to “EOA has no code” in foundation lessons; teach delegation authority/security before advanced implementation. Delegation authorization is not ordinary transaction calldata |
| PeerDAS | [Fusaka activation](https://ethereum.org/roadmap/fusaka/) reports December 3, 2025; [EIP-7594](https://eips.ethereum.org/EIPS/eip-7594) is Final; [mainnet config](https://github.com/ethereum/consensus-specs/blob/master/configs/mainnet.yaml) specifies Fulu epoch 411392 | Introduce sampled data availability in orientation and 9.2; leave erasure coding and commitment proofs to advanced study. Do not promise automatic throughput or fee outcomes |

The inspected [roadmap overview](https://ethereum.org/roadmap/) separates deployed upgrades from upcoming work. Summaries are useful for orientation, but EIPs can contain historically framed language and initial parameter values superseded by later upgrades. Read them in fork context.

## Established standards and engineering practices

| Subject | Evidence inspected | Scope and teaching decision |
|---|---|---|
| Token interfaces | [ERC-20](https://eips.ethereum.org/EIPS/eip-20) and [ERC-721](https://eips.ethereum.org/EIPS/eip-721), both Final | Module 07 already teaches these. Add requirement extraction and implementation comparison. Interface status does not certify any token's economics or behavior |
| Structured signing | [EIP-712](https://eips.ethereum.org/EIPS/eip-712), Final Interface | Advanced wallets: typed data and domain separation help define what is signed; replay policy remains an application responsibility |
| Contract-account transaction infrastructure | [ERC-4337](https://eips.ethereum.org/EIPS/eip-4337), consulted header Final | Established smart-account standard, not a native consensus transaction type. Teach UserOperations, bundlers, EntryPoint and paymasters after calls/signatures/authorization; choose and verify a concrete implementation/version for any future lab |
| Client/API specifications | [execution APIs](https://github.com/ethereum/execution-apis), [execution specification](https://github.com/ethereum/execution-specs), [consensus specification](https://github.com/ethereum/consensus-specs), [client roles](https://ethereum.org/developers/docs/nodes-and-clients/) | Introduce source roles, not a blanket compatibility claim. Public JSON-RPC and Engine API have different consumers and exposure boundaries |
| Engineering practice | Repository's existing tests, invariants, explicit manifests, pinned snapshots and local-only secrets discipline | Preserve and deepen. These practices support evidence; passing local tests does not establish full protocol compatibility or production security |

## Planned upgrades and active proposals

| Subject | Consulted status and evidence | Coverage decision |
|---|---|---|
| Glamsterdam | [Upgrade page](https://ethereum.org/roadmap/glamsterdam/), updated October 16, 2026: testnet testing, mainnet date not set. Inspected mainnet consensus config leaves Gloas epoch at sentinel `18446744073709551615` | Planned/testnet, not taught as mainnet-active. Mention L1 scaling, block building and state-access work; no activation date promised |
| Enshrined proposer-builder separation | [EIP-7732](https://eips.ethereum.org/EIPS/eip-7732), consulted header Last Call, deadline November 1, 2026; associated with Glamsterdam | A passed deadline is not evidence of a status transition. Teach as an active proposal; contrast with existing external proposer/builder arrangements after their trust assumptions are explained |
| Block-level access lists | [EIP-7928](https://eips.ethereum.org/EIPS/eip-7928), consulted header Last Call | Advanced L1 execution/scaling investigation; distinguish block-level access information from a promise that every client already executes transactions in parallel |
| Hegotá | [Upgrade page](https://ethereum.org/roadmap/hegota/), updated October 16, 2026: planning; expected Q2 2027, unconfirmed. Mainnet config leaves Heze epoch at the same sentinel | Preserve as a plan with evolving scope, not an installation target or course prerequisite |
| Inclusion lists / censorship resistance | [EIP-7805](https://eips.ethereum.org/EIPS/eip-7805), Draft; Hegotá page schedules FOCIL | Teach the problem and proposed trust/liveness tradeoffs; do not claim every valid transaction currently has this protocol inclusion mechanism |
| Frame transactions | [EIP-8141](https://eips.ethereum.org/EIPS/eip-8141), Draft; Hegotá page schedules it | Advanced account-validation comparison, separate from deployed 7702 and standard ERC-4337 |

Config sentinel values and roadmap text corroborate that the inspected configurations do not schedule those forks at finite mainnet epochs. They are not an independent live-network probe. Default branches are mutable and may contain future work; published course investigations must record a selected release or immutable commit plus network. No source here establishes universal L2 adoption of any L1 change.

## Experimental research and speculative architectures

| Direction | Inspected primary-source entry point | Course boundary |
|---|---|---|
| Faster/single-slot finality | [Single-slot finality research overview](https://ethereum.org/roadmap/single-slot-finality/) | Study latency, message/aggregation cost and validator participation tradeoffs. Do not reuse historical validator-count examples as current measurements |
| Stateless verification, state/history expiry | [Statelessness overview](https://ethereum.org/roadmap/statelessness/) | Separate witnesses/current-state verification, historical-data retention and state-expiry proposals. Do not imply every retention optimization is absent until full statelessness exists |
| Post-quantum migration / Lean research | [Research directory](https://ethereum.org/community/research/) and [quantum-resistance overview](https://ethereum.org/roadmap/security/quantum-resistance/) | Research goals and candidate constructions, not a deployed replacement of all account/validator/commitment cryptography. Require deeper cryptographic sources before teaching implementations or numerical security claims |
| Proof-based verification, privacy and alternative architectures | Research directory and linked author/specification discussions | Optional advanced investigations. A validity-proof application is not automatically private, and an author proposal is not the Ethereum network's adopted architecture |

Primary sources also require scrutiny. The inspected quantum overview includes a claim that a KZG trusted setup remains secure against quantum attackers. Do not use this to teach quantum resistance: setup honesty and hardness against quantum algorithms are different assumptions. Record this as a source-quality question for specialist review; the foundation course need not resolve it to teach current signing assumptions. Similarly, a roadmap page's confident future tense does not upgrade a candidate design to production status.

## History, governance and participation sources

- [Original whitepaper](https://ethereum.org/whitepaper/): a historical source for programmable execution, not an up-to-date protocol specification; its own introduction warns about this scope.

- [EIP-779](https://eips.ethereum.org/EIPS/eip-779): the DAO fork's state intervention, useful for separating application execution rules and social decisions.
- [EIP-150](https://eips.ethereum.org/EIPS/eip-150): resource repricing and call-gas consequences; historical values are not a current gas table.
- [EIP-1](https://eips.ethereum.org/EIPS/eip-1): proposal types, workflow, editorial process and document structure. Read alongside deployment evidence rather than treating editorial state as network activation.
- [Ethereum governance](https://ethereum.org/governance/): stakeholder roles and offchain coordination. It does not describe a protocol-wide token ballot.
- [ethereum/pm](https://github.com/ethereum/pm): agendas and meeting records for tracing discussion/coordination; select the specific dated entry when drafting a task.
- [EIP-7732 discussion](https://ethereum-magicians.org/t/eip-7732-enshrined-proposer-builder-separation-epbs/19634): inspected historical posts 2–3 debate relay trust, market structure and implementability. Those posts do not determine the current spec or activation state.
- The research directory points learners toward Ethereum Research and related primary discussions; each author's claim must be evaluated on its own evidence.

## Refresh procedure

Before drafting a lesson and before publishing a new edition: record the claim, network, check date, specification revision, document maturity, activation/config/release evidence and learner impact. Recheck roadmap pages against fork-specific specifications, client releases and activation records. If sources conflict, state exactly which claims conflict and leave activation unconfirmed until corroborated. Never turn a target date into an observed event.

Pin source revisions for assigned excerpts so independent study remains reproducible; also link the current page for comparison. Avoid “latest” as an undocumented tool or spec version. A later editor should update the status register and affected lesson scopes together, then rerun any affected lab. This proposal creates no scheduled monitoring or recurring automation.
