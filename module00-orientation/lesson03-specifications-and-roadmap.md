# Lesson 0.3 — Read a specification and investigate a capability claim

**Module:** [00 — Orientation](README.md)\
**Prerequisites:** Lessons [0.1](lesson01-architecture-and-trust.md) and [0.2](lesson02-architectural-turning-points.md). No ability to read protocol pseudocode is assumed.

## Learning objectives

Navigate an EIP, extract a bounded requirement, distinguish document maturity from deployment, and resolve a roadmap claim using appropriately dated evidence. State the limits of your investigation instead of filling gaps with guesses.

## 0.3.1 — Different documents answer different questions

A **specification** describes required behavior. A **reference implementation** expresses behavior in executable form, but is not automatically the software every operator runs. A **release** is a particular published software version. A **deployment** puts software or protocol rules into use in a specified environment. A **testnet** is a network for testing; **mainnet** is the production network. Testing a change on one does not activate it on the other.

An **Ethereum Improvement Proposal (EIP)** documents a proposed feature, standard or process. Standards Track categories include Core protocol changes, Networking, Interface and ERC application conventions; Meta proposals concern processes, and Informational proposals describe guidance. The **status** records document progress. Draft and Review precede possible Last Call and Final; Stagnant and Withdrawn do not mean deployed; Living documents can continue evolving. Dependencies identify other documents a proposal relies on. Editors manage the document process, not a unilateral right to activate rules. [EIP-1](https://eips.ethereum.org/EIPS/eip-1)

An **ERC** commonly specifies application behavior such as token interfaces. A contract can expose an interface without behaving honestly. A protocol's rules and an application's conventions also have different adoption paths. “This is standardized” and “this contract correctly implements that version” are different claims.

Read normative words carefully. **MUST** expresses an obligatory requirement; **SHOULD** permits justified exceptions; **MAY** expresses permission. Before turning a sentence into a test, identify its subject and conditions. A sentence about an RPC client's behavior does not automatically constrain a wallet UI. A historical Rationale paragraph explains a decision; it may not prescribe current behavior. For formal keyword definitions, EIP-1 points to RFC 2119 and RFC 8174.

## 0.3.2 — A reading procedure that bounds the work

Open the title and header first. Record number, type/category, status and revision. Read Abstract and Motivation for the problem. Scan Specification for the part relevant to your question. Read Rationale for alternatives, then Backwards Compatibility and Security Considerations for assumptions and failure cases. Follow `requires` only when a dependency blocks understanding of the bounded question. You are not required to master every dependency to identify what evidence is missing.

Use a three-column note: statement, source location, interpretation. “The authors propose X because Y” is different from “X is required on mainnet now.” If a symbol is unknown, record it and ask a specific next question. For example, you can identify that a design needs signature verification without implementing its curve arithmetic. Conversely, you cannot claim a cryptographic security level just because the abstract uses the word secure.

A **revision** identifies the content inspected. On GitHub, open the source file and its History, choose a commit, and copy the resulting link with the commit hash in the path. A branch such as `master` or `main` can change; a commit link selects a particular snapshot. No account or repository checkout is required for this reading workflow.

## 0.3.3 — Worked requirement reading, not an implementation tutorial

Consider [ERC-20](https://eips.ethereum.org/EIPS/eip-20), Specification → Methods. It permits certain metadata methods to be optional, while transfer handling includes obligations around Boolean failure results. The methodological lesson is to separate an optional display feature from a safety-relevant behavior.

Suppose a fictional interface displays a blank symbol. Before declaring noncompliance, check whether the missing method is required. Suppose a caller credits a payment even when a transfer reports failure. That requires an accounting investigation rather than a cosmetic fix. The source claim supplies a requirement; it does not supply a completed test or establish what any deployed token does.

An evidence note might say: “I inspected Methods, recorded the requirement's subject and condition, and would compare the caller's behavior under a reported failure.” It should not say “all tokens return exactly the same thing.” Module 07 teaches enough token mechanics to build those tests. Here you are learning to formulate a question the source can actually answer.

## 0.3.4 — Four labels, with two independent axes

Use these labels for capability claims:

| Label | Meaning | Suitable evidence |
|---|---|---|
| Production deployed | The claimed mechanism is active in a named production environment | Activation record, versioned network rules/configuration and relevant releases; independent chain observation where needed |
| Standard or established practice | A documented interface or convention is used; particular support varies | Standard status and version, implementation documentation and compatibility evidence |
| Active proposal / planned upgrade | Work is proposed, scheduled or tested, with no established production activation for this claim | EIP status, upgrade scope, devnet/testnet work and dated coordination records |
| Experimental research | Candidate mechanisms and unresolved questions are being investigated | Research argument, assumptions, model, prototype or measurement |

The first axis is **document state**; the second is **where behavior exists**. A Final ERC need not require a network fork at all. A testnet implementation can exist while its EIP remains under review. A research prototype may be executable without being safe, practical or scheduled for production. Store both axes rather than forcing all evidence into one progress bar.

Scope the claim tightly. “A validity proof checks this computation” is narrower than “this rollup is secure.” “A client has code for a future fork” is narrower than “mainnet activated the fork.” A source can be authoritative for one and insufficient for the other.

## 0.3.5 — Worked deployment investigation: blobs

Question: are blob transactions a production mechanism or only a scaling proposal? Start with [EIP-4844](https://eips.ethereum.org/EIPS/eip-4844) to identify the proposed mechanism and document status. Then consult [Dencun's activation explanation](https://ethereum.org/roadmap/dencun/) and the [fork timeline](https://ethereum.org/ethereum-forks/#dencun) for mainnet context. These sources associate the mechanism with an activated upgrade; proposal status alone would not have established that.

Now narrow the result. Blob availability does not imply permanent retrieval, and later upgrades can change parameters or distribution rules. The correct research product separates the mechanism's existence from its current capacity, fee and retention settings. If the task asks for today's numerical limits, the activation article is only a starting point; consult the relevant current fork specification rather than lifting an old parameter table.

Record: claim and network; specification title/section/revision; activation evidence; date checked; classification; unresolved limits; developer implication. For this example, the implication is to plan durable application evidence separately from temporary publication. The worked example does not answer the different account/block-construction comparison in your exercise.

## 0.3.6 — Roadmap reading as of 2026-11-27

A roadmap is a changing coordination tool, not an executable schedule. The consulted official pages describe [Pectra](https://ethereum.org/roadmap/pectra/) and [Fusaka](https://ethereum.org/roadmap/fusaka/) as deployed. They describe [Glamsterdam](https://ethereum.org/roadmap/glamsterdam/) as testing on testnets with mainnet date unset, and [Hegotá](https://ethereum.org/roadmap/hegota/) as planned with unconfirmed timing. This is a dated reading, not a perpetual statement. Use the [source register](../docs/ethereum-status-register.md) to compare the recorded baseline with newly checked evidence.

EIP-7732 concerns enshrined proposer-builder separation: moving defined block-production roles/rules into the protocol. EIP-7928 concerns block-level access information for execution. FOCIL (EIP-7805) addresses transaction inclusion/censorship resistance, while EIP-8141 proposes frame transactions for account validation/execution/payment. These are active proposal/upgrade topics in the consulted sources, not capabilities this course assumes on mainnet. [EIP-7732](https://eips.ethereum.org/EIPS/eip-7732), [EIP-7928](https://eips.ethereum.org/EIPS/eip-7928), [EIP-7805](https://eips.ethereum.org/EIPS/eip-7805), [EIP-8141](https://eips.ethereum.org/EIPS/eip-8141)

Research also explores faster finality, stateless verification and post-quantum migration. **Stateless verification** uses supplied evidence to check state changes without the verifier maintaining the usual full state database. **Post-quantum** refers to designs intended to remain secure against relevant quantum attacks. These goals involve distinct resource and cryptographic assumptions. Neither phrase means all clients or accounts already use the candidate design. See the [research directory](https://ethereum.org/community/research/) as a directory of questions, not a list of completed features.

## 0.3.7 — Contradictions, missing pages and honest uncertainty

Suppose an old meeting note says delegation lasts for one transaction, but a later specification defines persistent delegation until changed. The first source may accurately describe an earlier proposal. Report the difference with dates instead of merging them into a nonexistent mechanism. A deployment announcement answers when adoption occurred; an older discussion explains why people were considering a design. Neither replaces the other.

When sources conflict, first check scope, date and revision. Then prefer the relevant versioned specification for rules and corroborated activation evidence for production status. Do not resolve a conflict by counting search results. If evidence remains insufficient, write “activation not established by these sources” and name the next record needed. This is a bounded conclusion, not failure to complete the investigation.

The [assigned source packet](sources.md) supplies pinned EIP/config links and fallback source descriptions for the exercises. If an external service is unavailable, record the access failure and use the packet to analyze the dated baseline; label current status unverified. Never substitute a fabricated quote or present the lesson's illustration as a live observation. When an EIP's dependency list is too advanced, narrow your investigation to the assigned sections and record the unknown mechanism explicitly.

## Knowledge checks

1. Can a Final standard exist without a consensus upgrade? Explain using the two axes. (§0.3.1,4)
2. What evidence would distinguish future-fork code from current network behavior? (§0.3.4–5)
3. Why is an old motivation section insufficient for today's numerical capacity claim? (§0.3.5)
4. When two dated accounts differ, which question should you ask before calling one false? (§0.3.7)

Complete the [independent investigation](exercises/lesson03/lesson03.md), then [Lesson 0.4](lesson04-governance-and-contribution.md).
