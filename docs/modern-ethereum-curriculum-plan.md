# Proposed curriculum extension: modern Ethereum and ecosystem literacy

Historical planning record: this direction was subsequently approved. The comprehensive course direction is now implemented on the curriculum branch, including Modules 02–10 and block-production additions; see the [current validation and coverage report](course-wide-coverage-and-validation.md). The original proposal below is retained to explain scope and later-phase intentions. Reviewed 2026-11-27. This extends the [Module 01 instructional audit](module01-instructional-audit.md); it does not replace its pilot or authorize a rewrite. Supporting documents: [current capability and source register](ethereum-status-register.md) and [post-foundation roadmap](post-foundation-roadmap.md).

## Recommendation and scope

Add an introductory Module 00 with four chapters: architecture and trust boundaries; architectural turning points; specifications and roadmap evidence; governance and contribution pathways. Keep Modules 01–10 in their current order with their current Lab Escrow checkpoints. Add context at the point where a learner can apply it. Keep advanced infrastructure, cryptography, wallet engineering and research in the separate post-foundation roadmap.

Module 00 should be a guided orientation with observable research skills, not a protocol survey that presumes the mechanisms it names. A learner may finish it able to locate a consensus specification without yet understanding its algorithms. Modules 01–10 must continue to teach their own engineering prerequisites. The local Anvil escrow remains a bounded integration project; completing it should not imply readiness to operate validators, audit arbitrary contracts, or implement cryptography independently.

## Repository audit

Method: inspect the root README/setup, module indexes, textbook content and exercise specifications for ecosystem concepts and research practice; compare their placement with the current primary sources in the status register. The detailed requirement-by-requirement Module 01 assessment map remains in the earlier audit. This extension evaluates curricular coverage and sequencing, not a complete technical validation of every example or a new 30-lesson assessment audit.

| Existing material | What it actually teaches | Gap or implication |
|---|---|---|
| README and setup | Ten-module progression, Foundry, local accounts, terminal/Python bridge, explicit local RPC | No architectural orientation or contribution pathway. Local tooling is useful, not intrinsically obsolete |
| 1.1 pilot; 1.2; 1.3 §1.3.1–5 | Key/address model, transactions/fees, execution and consensus clients, validators, finality limits | Ecosystem is not entirely absent. Connect the roles; keep deeper prerequisites in Module 01. EOA simplification needs a named modern exception |
| 2.1–2.3 | JSON-RPC layers, missing receipts, simulation boundaries, ABI and selector limitations | Teach how to locate the normative API/schema and distinguish public RPC from the client Engine API; avoid suggesting ABI is a trust guarantee |
| 3.1–3.3 | Solidity, pinned compiler/target, deployment artifacts, immediate callers including wallets | Explain why compiler version, EVM target and node hardfork are separate; Cancun is a compatibility baseline, not a description of current mainnet |
| 4.1–4.3 | Logs, payable calls, state machines, deadline context | Add wallet/signature/application boundaries after calls are taught, not a smart-account implementation assignment |
| 5.1–5.3 | Unit tests, traces, fuzz/invariant reasoning | No route from an observed discrepancy to upstream specification/test contribution; teach small reproducible reports |
| 6.1–6.3 | Reentrancy, authorization/griefing, solvency and review | Strong local security core. Add responsible disclosure and modern account assumptions; do not replace threat modeling with a checklist of famous hacks |
| 7.1–7.3 | ERC-20/721 semantics, interface limits, proxies/oracles and adversarial dependencies | References exist but following a normative requirement and comparing it with implementation is not explicitly taught |
| 8.1–8.3 | Logs, persistence, replay, checkpoint recovery | Add provider retention/availability and specification boundaries. A derived database is not independently verified consensus evidence |
| 9.1–9.3 | Network/deployment identity, rollup/bridge stages, fee differences, transaction reconciliation | Useful contemporary material already present; 9.2 exercise uses synthetic evidence only. Add bounded real-document investigation and explicit operator/admin/data-availability assumptions |
| 10.1–10.3 | Local escrow, indexer, security tests, recovery and handoff limits | Keep narrow scope. Add an applicability/next-step note rather than bridges, tokens, account abstraction or a validator to the capstone |
| Across the course | Lessons and exercises are separate, with predictions and evidence | No connected history, governance, EIP lifecycle literacy, roadmap status discipline or explicit contribution progression |

Findings that challenge the initial framing: the repository is not mainly a historical development tutorial, nor does it universally equate Ethereum with Solidity. It already teaches several modern trust boundaries. Keeping Solidity 0.8.30 and a Cancun target can be a defensible reproducibility choice; independently verify support and explain the choice rather than updating tooling simply because a newer version exists. Conversely, a disclaimer about “advanced accounts” alone is insufficient preparation for modern wallet-security reasoning.

## Proposed Module 00 — Evolution, architecture, ecosystem and participation

Proposed destination: `module00-orientation/`, with an index, four textbook chapters, four separate exercise specifications and an assessment. These files are not created in this change. Add Module 00 before the existing ten modules without renumbering them. No wallet connection, public transaction, paid service, funded account, validator hardware or forum account is required.

### 0.1 — Follow an intent through the system

Prerequisites: reading technical prose and opening public documentation. Teach bit/byte/hex, hash versus signature at a conceptual level, state versus history, transaction versus execution, validation versus consensus, and an interface versus an implementation. Cryptographic derivation and execution detail remain in Module 01.

Teach the responsibilities and interactions of application UI, wallet/signer, SDK, RPC provider, execution client, consensus client and validator. Name representative implementations from the current client documentation, explaining that multiple clients implement common rules and that running a node does not require proposing blocks. Introduce libraries, compilers, testing tools, explorers and indexers as different tools rather than interchangeable sources of truth. Add rollup sequencer, proof/dispute system, L1 settlement contract and bridge as a separate path with additional assumptions.

The chapter should include an annotated architecture diagram and a worked journey of a fictional read request and a separately authorized state change. Label what is signed, who sees it, who executes it, who selects history, and where a UI can mislead. Explain RPC service dependence, key custody, implementation bugs/client diversity, sequencer ordering, upgrade authority and data availability. Define every role before the diagram asks the reader to use it.

### 0.2 — Architectural turning points

Prerequisites: 0.1 terminology. Teach the following cases using the four questions in the table. Dates locate a transition; memorizing them is not an objective. Give a fully worked transition analysis distinct from the assigned case. Older source terminology such as “miner” must be labeled historical rather than silently reused for today's proposer.

| Turning point | Original problem and constraints | Decision | Tradeoff | Developer consequence today |
|---|---|---|---|---|
| Programmable shared execution | Agreeing on application state without one application's server deciding it | Deterministic EVM execution and metered resources | Public execution/data and limited capacity; errors can affect shared assets | Design explicit state, resource bounds and authority; no secret storage merely because a variable is private |
| DAO fork and social recovery boundary | Severe application failure challenged the relationship between accepted execution and community legitimacy | Irregular state intervention documented in EIP-779 | Recovery versus contested expectations about immutability | Consensus/governance and application correctness are different layers; forks require chain identity and replay awareness |
| Gas repricing after resource attacks | Cheap operations could impose disproportionate node cost | Repricing and call-gas rules, illustrated by EIP-150 | Compatibility changes versus sustainable validation | Avoid treating old gas schedules or fixed stipends as permanent security assumptions |
| London / EIP-1559 | First-price bidding made fee selection volatile and inefficient | Base fee, fee caps and priority fee | More structured pricing, not guaranteed low fees | Separate value, work, caps and actual paid fee in 1.2 |
| Beacon Chain, Merge and withdrawals | Replace proof-of-work while preserving existing execution state and applications | Proof-of-stake consensus joined existing execution; withdrawals followed separately | Validator/consensus complexity and changed incentives | Use EL/CL roles and PoS finality; mining is historical context, not a current lab prerequisite |
| Rollup scaling, Dencun and Fusaka | L1 throughput and data bandwidth constrain broad participation | Rollup execution with L1 settlement; blobs then PeerDAS improve data availability scaling | More component boundaries; data retention and operational assumptions matter | Distinguish data availability, execution correctness, inclusion and withdrawals; do not promise permanent blob storage |
| Programmable accounts | Fixed EOA authorization and transaction workflows constrain wallet functionality | Contract-account infrastructure such as ERC-4337 and deployed EIP-7702 delegation | More validation, delegation and service dependencies | Empty-code/EOA heuristics are limited; authorization and supported wallet behavior need explicit review |

Source assignments: EIP-779, EIP-150, EIP-1559, EIP-3675, EIP-4844, EIP-7594 and EIP-7702, linked in the status register. Use the Merge page to distinguish its activation from later withdrawals. Source details must be checked during lesson drafting. Do not teach mining installation, Ethash implementation, deprecated testnet operation or abandoned execution-sharding plans as current practical skills. Retain narrowly relevant history for interpreting compatibility and security behavior.

### 0.3 — Read specifications and separate status claims

Prerequisites: 0.1–0.2; define specification, normative requirement, implementation, deployment, fork, testnet and mainnet first. Teach reading an EIP's header, type/category, status, motivation, specification, rationale, compatibility/security sections, dependencies and linked discussion. Teach MUST/SHOULD/MAY before asking learners to extract requirements. Distinguish Core changes from application interfaces/ERCs and Meta/process proposals. A proposal number or Final document status alone is not evidence that a feature is activated on a particular chain.

Use EIP-1 for the document workflow and the status register's four evidence categories. Demonstrate a source trail from an EIP to its discussion and relevant specification/release or activation evidence. Show version/date/commit capture and how to report uncertainty when sources disagree. Do not require a beginner to read every pseudocode branch or every dependency recursively. Teach “identify an unknown and bound the next research step” as a valid skill.

Worked example: trace a historical deployed change with different source material from the independent comparison. Teach the worksheet fields: claim, network, source role, document status, deployment evidence, retrieval date/revision, uncertainty and developer impact. The register is instructor planning evidence, not a completed student worksheet.

### 0.4 — Follow decisions and contribute responsibly

Prerequisites: 0.3; teach repository, issue, pull request, release/tag, maintainer, review, CI, contribution guide and security policy. Demonstrate browser-based reading before any Git-based optional workflow. Explain roles of users, application developers, researchers, client teams, EIP authors/editors, validators and node operators. Ethereum protocol governance is offchain; it is not a protocol-wide ETH-holder ballot or a decision imposed by one foundation. EIP editorial status, client implementation, coordination and network adoption are distinct evidence.

Teach how to follow an AllCoreDevs agenda/notes entry, use an EIP's discussion link, locate research through Ethereum Research and Ethereum Magicians, and distinguish a design argument from a normative decision. Research forums are primary evidence of what an author proposed, not proof of deployed behavior. Introduce the execution and consensus specification repositories as contribution destinations after appropriate preparation.

Worked example: navigate a public project from README to contribution guide, a relevant issue and its test/review context. Show a useful local report structure: environment, expected behavior, actual behavior, minimal reproduction, source basis, scope and uncertainty. Teach responsible private reporting under the project's security policy. Students draft locally; submitting an issue, PR or forum post is optional and never a grading requirement.

### Proposed investigations and prerequisite map

These are exercise designs for later drafting, not student answer files. Each exercise must begin with a textbook demonstration using a different case. No completed implementation is supplied.

| Investigation | What must be taught first | Explicit research direction | Independent evidence and completion criterion |
|---|---|---|---|
| 0.1: map a read and authorized transaction, then add an L2 hop | 0.1 roles, basic primitives, source trust and annotated journeys | Consult the node/client architecture sections linked in the register to verify EL/CL responsibilities | `system-map.md`: justify each component/arrow and at least one failure assumption per boundary; distinguish direct observation from trust |
| 0.2: analyze one turning point, such as London | 0.2 four-question method; 0.1 resource and authorization vocabulary | Assigned EIP-1559 Motivation/Rationale and its historical context; do not require fee-formula derivation until 1.2 | `transition-review.md`: original constraints, decision, supported tradeoff and present consequence with source locations; assess causal reasoning, not dates |
| 0.3: compare deployed EIP-7702 and proposed EIP-7732 | 0.3 workflow, source roles and deployment verification method | Read header/abstract/security summary, linked discussion and relevant upgrade/config evidence; precise current status must be rechecked at assignment time | `status-investigation.md`: separate document status from network deployment; retain revision/date and unresolved uncertainties; no protocol implementation required |
| 0.4: reconstruct one engineering disagreement and prepare a contribution draft | 0.4 governance, argument versus decision, repository and disclosure workflows; teacher explains any debate-specific vocabulary | Assigned EIP-7732 discussion posts 2–3 (April 2024) examine relay trust versus market structure; trace to current EIP and a relevant `ethereum/pm` entry. This is historical debate, not a current decision record | `participation-review.md`: fairly paraphrase both arguments, identify supporting evidence and a remaining question; `contribution-draft.md`: small documentation/test/report proposal consistent with project guidance, kept local |

If a specified source disappears, the lesson must supply an instructor-selected archived revision or a documented replacement with the same teaching goal. An inaccessible page must not become a hidden prerequisite. For 0.4, later teaching must provide a dated meeting-note excerpt and explain how it relates; students should not be sent to find an unspecified decision in years of meetings.

Proposed assessment: 25% architecture and trust boundaries, 20% historical causal reasoning, 30% specification/status evidence, 25% governance and contribution quality. Require revision for category errors such as “Final means deployed everywhere,” “a wallet is a node,” or “one receipt proves bridge completion.” Students may research with citations; no speed or length limit, no points for public posting. Final rubric wording and examples should be reviewed before assigning it.

## Integration into Modules 01–10

Module 00 introduces locations and distinctions. The following additions teach mechanisms when the learner has enough engineering context. Retain existing implementation exercises and evidence requirements; add focused investigations rather than turning every lesson into a literature review.

| Module and insertion point | Proposed teaching addition before any new task | Independent application after teaching |
|---|---|---|
| 01: 1.1, 1.2, 1.3 | Name plain EOA scope and deployed delegation exception; connect 1559 to actual fees and Merge to EL/CL roles. Complete gaps in earlier audit first | Explain which lab assumptions cannot be generalized to all accounts or public consensus; no 7702 signing task |
| 02: 2.1–2.3 | Locate execution API specification, distinguish public JSON-RPC from authenticated EL/CL Engine API, provider claims from verification, ABI from behavior | Compare one already-taught RPC response with its normative schema and report version/source; prerequisites: JSON quantities and error handling |
| 03: 3.1 and 3.3 | Compiler version versus EVM target versus node hardfork; library/tool provenance; wallet callers and deployment reproducibility | Explain supported deployment environment in the existing manifest; verify one documented capability against pinned versions rather than “latest” |
| 04: 4.2–4.3 | Contract-wallet flows and boundary between a call, signature authorization and application policy; preview typed-data/domain separation only after signatures are explained | Analyze an authorization flow with one changed caller; defer signed-message implementation to advanced wallet work |
| 05: 5.2–5.3 | Minimal reproducible failures, deterministic inputs, client/spec versus application test scope | Draft a local bug report from a test failure with expected/observed behavior and reproduction; don't publish automatically |
| 06: 6.2–6.3 | Delegation/contract-wallet authority, signer compromise, disclosure process; separate safety, liveness and operator trust | Extend an authority/threat matrix with a supported smart-wallet actor and a local disclosure draft; don't require a full smart-account implementation |
| 07: 7.1–7.3 | Normative ERC reading, requirements versus optional metadata, interface compliance versus economic behavior and upgrade power | Extract a requirement and turn it into a test; keep allowance-ledger fixture explicitly incomplete as existing exercise requires |
| 08: 8.1–8.3 | Provider retention/access limits, pruned versus historical state, blob retention versus durable application evidence | Document what happens when evidence is unavailable; compare supported provider capabilities using documentation, without assuming every node serves every historical query |
| 09: 9.1–9.3 | Rollup-specific sequencer, proposer/prover/challenger, admin upgrades and data availability; L1 fee versus rollup total fee; operations and client diversity | Extend synthetic bridge reasoning with a real network's official architecture/security documents selected during drafting. Identify exit/upgrade assumptions and unknowns, not a chain ranking or live bridge transfer |
| 10: 10.3 handoff | State what the local capstone does and what external infrastructure/security claims its evidence cannot establish | Add a short applicability and next-study rationale to the handoff; no change to native ETH, single-chain escrow or SQLite indexer requirements |

## Implementation order and review gates

1. Review the proposal, status register and advanced-roadmap boundaries. Agree that Module 00 is orientation and that 01–10 remain the engineering core. No extra module files or assessment changes are created at this stage.
2. Finish learner review of the existing 1.1 pilot. Prioritize the already-documented 1.2/1.3 prerequisite gaps; adding roadmap vocabulary will not fix compressed teaching.
3. Draft 0.1 textbook and separate exercise as the next pilot, including diagram, glossary, worked interpretation and requirement map. Test with the stated independent learner profile before drafting the rest of 00.
4. Draft 0.2–0.4 one at a time, select exact research excerpts and revisions, and review their exercises for hidden cryptographic/consensus assumptions. Then add the 00 index, assessment and root navigation.
5. Integrate 01–10 additions module by module. For each, review teaching/exercise dependencies and run the relevant local examples. Revisit the compiler/target/hardfork matrix in a separate tooling validation change, without silently changing the current baseline.
6. Publish the advanced roadmap as a separate route after review. Keep research reading optional for core completion; refresh capability labels before each edition or when a relevant activation/standard changes.

Use the textbook standard in the earlier audit for every draft: prerequisites, defined vocabulary, mechanisms and assumptions, worked commands/results, misconceptions, knowledge checks, bounded research, and observable evidence. Preserve independent implementation; teaching should demonstrate an analogous problem, not ship a student's completed task. No arbitrary word limits should substitute for a coverage review.

## Review acceptance criteria

- Each new exercise requirement names a taught section or an explicitly bounded source investigation; new terminology is taught before evaluation.
- The architecture map includes the relevant components, what crosses each interface, who controls it, and what evidence can fail there.
- Each history case explains problem, decision, tradeoff and modern consequence. Obsolete implementation details are included only with a stated security/compatibility purpose.
- Every time-sensitive capability has a network, checked date, source and separate document/deployment labels. Conflicts remain visible; roadmap targets are not taught as activation facts.
- Students practice specification reading, fairly evaluate a real technical disagreement, and prepare a responsible contribution without public posting or funds.
- Core module numbering, capstone scope, substantive security tests and evidence requirements remain intact. Advanced topics require explicit prerequisite bridges and separate completion criteria.
- An independent learner can complete each pilot and explain its outputs and limits. Author verification alone does not establish this criterion.

## Validation of this planning change

Checked local Markdown links, balanced code fences, public-file allowlist entries and `git diff --check`. All ten existing module directories remain; no Module 00 lessons, exercises, assessment or advanced implementation files were created. This change adds the three planning documents and their exact `.gitignore` exceptions. Existing 1.1 pilot edits and the earlier audit are retained. There is no executable change to test in this proposal. External sources were read for evidence, but live-chain activation was not independently measured and mutable source revisions will need pinning when assignments are drafted.
