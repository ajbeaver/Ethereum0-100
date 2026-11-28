# Lesson 0.4 — Follow decisions and make a useful contribution

**Module:** [00 — Orientation](README.md)\
**Prerequisites:** [Lesson 0.3](lesson03-specifications-and-roadmap.md), including source roles and document/deployment status. No public posting, code contribution, or Git expertise is required.

## Learning objectives

Explain who participates in Ethereum decisions, reconstruct a technical disagreement fairly, navigate an open-source project, and prepare a contribution whose scope and evidence another person can evaluate. Recognize when a security concern needs private handling.

## 0.4.1 — Governance is coordination among people running software

Protocol rules do not update themselves when a document is published. Researchers explore designs; authors propose changes; client teams implement and test them; operators decide which software to run; users and applications decide which network behavior they accept. Validators perform consensus duties under the adopted rules. Individuals can occupy several of these roles. Ethereum's protocol governance is offchain rather than a protocol-wide ETH-holder vote. The Ethereum Foundation participates but does not unilaterally make all participants run new software. [Governance overview](https://ethereum.org/governance/)

An EIP editor's approval addresses document/process requirements. A maintainer's merge accepts a change into a repository. A successful test shows a property under a test configuration. A scheduled fork coordinates expected activation. None of these events should be silently substituted for all the others. Decentralized governance still depends on expertise, review bandwidth and social coordination; openness does not make every argument equally well supported.

**AllCoreDevs** calls coordinate protocol engineering. Execution, consensus and testing meetings have different scopes. An **agenda** is what participants intend to discuss; **notes** summarize or transcribe what happened. An agenda item is not a decision. Notes can omit nuance or contain transcription errors. Follow the linked specification and subsequent evidence before making a present-tense claim. The [ethereum/pm repository](https://github.com/ethereum/pm) indexes these records.

## 0.4.2 — Where to follow a question

Use an EIP's discussion link to locate its design discussion, often on **Ethereum Magicians**, a forum for standards and ecosystem design. **Ethereum Research** hosts research arguments and exploratory architectures. A forum reply is primary evidence of what its author argued; it is not proof that everyone agrees or that an upgrade shipped. The [research directory](https://ethereum.org/community/research/) helps locate relevant communities without treating the entire directory as assigned reading.

Start with a precise question. “How is a delegation revoked?” is researchable. “Explain all account abstraction” is too broad to guide an initial investigation. Follow the EIP to its discussion, a dated meeting record, and the relevant specification or implementation. Keep author, date, claim, reasoning, evidence and open question distinct in your notes.

For block-building discussions, you need several additional terms. A **proposer** is the validator selected to propose a block; a **builder** assembles an execution payload, meaning the transaction/result portion. A **relay** in external proposer-builder infrastructure intermediates between those parties. **MEV**, maximal extractable value, concerns value associated with choosing, ordering or excluding transactions. Reducing reliance on a relay is not identical to removing economic concentration among builders. A design can improve one trust boundary while leaving another problem unresolved.

## 0.4.3 — Worked source trail: why an early account proposal is not today's rule

Open the [May 9, 2024 execution meeting 187 notes at a fixed revision](https://github.com/ethereum/pm/blob/70060e7bed4f8dc12be00cff8a11c43b977415ba/AllCoreDevs-EL-Meetings/Meeting%20187.md). Read the account-programmability summary and the transcript around the revocability discussion. The record describes early EIP-7702 design discussion, implementation work and unresolved questions, rather than mainnet activation. In particular, early descriptions of temporary account behavior should not be used as the present rule. Compare the current specification and Pectra's later activation evidence. [EIP-7702](https://eips.ethereum.org/EIPS/eip-7702), [Pectra](https://ethereum.org/roadmap/pectra/)

The source trail supports several different claims: a proposal was discussed; implementation effort and security questions mattered; later rules/activation must be checked elsewhere. It does not establish that every early idea survived unchanged. This is why a good report includes revision and date, not simply a URL with “EIP” in it.

To reconstruct a disagreement, write each position in a form its advocate could recognize. Identify the shared goal, the different assumptions or priorities, evidence that could discriminate between them, and the decision status. “One side wants safety and the other does not” usually conceals the actual tradeoff. Revocation convenience, implementation complexity and predictable authorization behavior can all be legitimate concerns.

The independent exercise uses a different argument about block construction and a separate consensus meeting passage. You will evaluate what the records establish without solving the underlying consensus research problem.

## 0.4.4 — Read an open-source project before changing it

A **repository** stores versioned files. An **issue** records a question, defect or proposal. A **pull request (PR)** proposes changes for review; its **diff** shows what changed. A **maintainer** has project responsibility and merge permissions. **CI**, continuous integration, runs automated checks on changes. A passing CI run is evidence about those checks, not proof that every semantic or security concern has been resolved.

In a browser, read README for purpose, supported scope and entry points. Locate CONTRIBUTING or equivalent guidance, then any security-reporting policy. Read the relevant issue and linked PR if one exists; check whether it is open, resolved or superseded. Read a small adjacent test to see how maintainers express behavior. If a guide names tools you do not know, treat their installation/build prerequisites as another task rather than pretending you ran them.

For a worked navigation example, open the [execution-apis README](https://github.com/ethereum/execution-apis/blob/9e85b16c7fb54a838c9a612842c138c2bdf9bc8d/README.md) and [contribution workflow](https://github.com/ethereum/execution-apis/blob/9e85b16c7fb54a838c9a612842c138c2bdf9bc8d/CONTRIBUTING.md). This project describes execution APIs rather than application contracts. Its workflow explains why specification changes need client review and test/conformance work. Finding a typo is a smaller contribution than adding an RPC method; the latter affects implementations and callers, not just a paragraph. You are reading the workflow here, not being asked to run its build tools.

The execution and consensus specification repositories are other future destinations. A useful first contribution might clarify an ambiguity or add a regression test. It need not invent a new consensus protocol. Code knowledge and project-specific test tooling are prerequisites for modifying implementation behavior; browser-based evidence gathering is a legitimate earlier step.

## 0.4.5 — Worked local report: separate observation from diagnosis

Suppose a fictional reservation tool displays “final” immediately after submitting a request. Your experiment captured only a transaction hash, and the node was disconnected before any receipt was read. A useful report would say:

- Environment: tool version, network and the isolated test conditions.
- Expected behavior: the label should reflect the strongest evidence obtained.
- Observed behavior: “final” appeared after submission without a receipt observation.
- Reproduction: prepare the request, submit once, interrupt the status lookup, capture the display and available transaction identifier.
- Interpretation: this demonstrates an unsupported label; it does not prove the transaction was lost or the contract failed.
- Scope: documentation/UI-state correction; no claim about mainnet consensus failure.
- Follow-up: reconcile the request before repeating a state-changing action, and test the uncertain-status branch.

This is a teaching example for a fictional tool, not a finding to publish. Its value comes from bounded evidence and a clear expected/observed difference. A useful contribution draft may also say “I have not reproduced this yet” or “this proposed wording needs a maintainer's check.” Honesty about missing verification makes review easier.

When you discover a bug, retain the failing inputs and convert the behavior into a small regression test when you have the relevant programming skills. Avoid expanding a documentation correction into unrelated refactoring. A reviewer should be able to identify the problem, intended behavior, evidence and limits without reconstructing your whole investigation.

## 0.4.6 — Responsibility, disclosure and progress

Read the selected project's security policy before describing a possible exploitable vulnerability publicly. If no policy is visible, look for an official private security contact and ask about reporting procedure without exposing exploit details. Never test suspected exploits on systems or funds you do not control. Local reproductions and private drafts are sufficient for this course. Public issue/PR/forum submission is optional and requires a deliberate separate choice.

If a page requires authentication, use the public file/history/raw views where available. If the page or old discussion is unavailable, use the [source packet](sources.md), retain the access failure and distinguish the dated baseline from fresh verification. If an issue has been closed, read its reason rather than assuming the author was wrong. If a discussion becomes hostile or too advanced, extract the narrow technical claim and identify the prerequisite you need next.

Contribution readiness grows from clear questions to documentation corrections, reproductions, tests and eventually implementation or research. The [post-foundation roadmap](../docs/post-foundation-roadmap.md) supplies routes beyond this course. You do not need permission from a central Ethereum authority to learn or prepare work, but a useful contribution still respects project scope, maintainer review and affected users.

## Knowledge checks

1. What is the difference between an EIP edit, a client merge and network activation? (§0.4.1)
2. Why can removing relay trust leave builder concentration unresolved? (§0.4.2)
3. How should a later design change affect interpretation of an old meeting note? (§0.4.3)
4. What information makes a report reproducible, and which claims should it avoid? (§0.4.5)
5. When should you avoid opening a public issue? (§0.4.6)

Complete the [independent exercise](exercises/lesson04/lesson04.md) and the [module assessment](assessment.md). Then proceed through [local setup](../setup.md) to [Module 01](../module01-foundations/README.md).
