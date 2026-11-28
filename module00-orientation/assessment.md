# Module 00 — Assessment

**Scope:** Lessons 0.1–0.4 and their exercises\
**Total:** 100 points. Open textbook and assigned sources; no public posting, funds, installations or implementation required.

Complete the exercises first. Create `assessment-answers.md` beside this specification. Use new reasoning for the scenarios below rather than pasting exercise answers. Cite the relevant lesson sections and source locations; clearly label the source packet when using an access fallback. There is no word limit. Unsupported confident claims earn less credit than correctly bounded uncertainty.

## A — Architecture and trust boundaries (25 points)

A ticketing application reads a contract through a provider, obtains a wallet authorization, submits a transaction and later displays an indexer's “confirmed” row. The operator says the indexer proves both the user's authorization and finality.

Explain the path from user intent to displayed result. Distinguish wallet/signer, provider, execution client, consensus client, validator and indexer responsibilities. Identify four boundaries and, for each, the input, controlling party, expected guarantee and evidence/limitation. Evaluate the operator's claim. Then explain which new boundaries appear if ticket payment moves to a rollup and a destination-chain claim is still outstanding. In the L1 path distinguish the pool, proposer, builder and optional relay: identify one valid-ordering risk and one infrastructure delivery assumption.

Prerequisites: 0.1, especially §0.1.3–5.

Grading: 7 points for correct roles and flow; 6 for four justified boundaries (1.5 each); 4 for evaluating what the indexed record can establish; 4 for the changed rollup/bridge path; 4 for proposer/builder/relay distinctions and ordering/delivery assumptions. Award partial credit for correct reasoning with a missing detail; no credit for merely listing names without relationships.

## B — Historical engineering reasoning (20 points)

Compare the transition from proof of work to proof of stake with the progression from blob publication to sampled availability. For each, explain the original constraint, the decision, a tradeoff and a present consequence. Identify one obsolete practice that is unnecessary for this course and one historical fact still relevant to security or compatibility. Use the chapters and their linked references; no additional unbounded research is assigned.

Prerequisites: §0.2.1,6–9.

Grading: 8 points for the two causal chains' constraints/decisions (4 each); 6 for justified tradeoffs and developer consequences (3 each); 4 for the obsolete/relevant distinction; 2 for source/date context. Do not award points for dates alone or an exhaustive chronology.

## C — Specification and status evidence (30 points)

A hypothetical project README says: “A merged implementation and a passed Last Call deadline mean the new protocol behavior is available to all Ethereum applications. Its research prototype also proves it will scale safely.”

1. Separate the four claims about implementation, document status, deployment and research. For each, identify the evidence still needed and a justified status label. Do not assume the unnamed change is any particular EIP. (12 points: 3 per claim.)
2. Using the fixed EIP/config/upgrade assignments from Exercise 0.3, explain how you would detect a later mainnet activation without confusing it with a document edit. Include the network, revision, check date, corroborating records and uncertainty policy. You may reuse source references but must apply the method to this question. (10 points: 2 for scope, 2 for revisions/date, 4 for relevant evidence, 2 for uncertainty.)
3. Select one requirement or security topic from either assigned EIP. Identify its section, responsible component, condition or assumption, and a bounded next investigation. No cryptographic or consensus implementation is required. (8 points: 2 each.)

Prerequisites: §0.3.1–7 and the source packet. A source access failure can receive full methodological credit when correctly reported with a dated-baseline analysis and a specific verification step; it cannot be presented as current observation.

## D — Participation and responsible contribution (25 points)

A newcomer wants to announce a protocol change because one forum participant agreed with it, and separately wants to post details of a suspected wallet-draining bug in a public issue.

Explain what role the forum agreement plays and which specification, implementation, coordination and adoption steps remain distinct. Use the historical debate or test-generation passage assigned in Exercise 0.4 to illustrate why a discussion record has limited evidential scope. Then propose a responsible local workflow for each concern, including a contribution draft's contents, project guidance, verification and appropriate reporting channel. Do not provide exploit details or post anything.

Prerequisites: §0.4.1–6.

Grading: 7 points for governance/adoption distinctions; 6 for a fair, sourced application of the historical passage; 7 for a useful scoped contribution workflow; 5 for responsible private handling and honest verification limits.

## Review and readiness

**90–100:** Strong orientation; **75–89:** Ready with targeted review; **below 75:** Revisit weak sections and revise. Score each criterion independently and retain the reason for deductions.

Regardless of total, correct these before proceeding: treating a signature as encryption, an indexer as consensus, Final as universal deployment, a source receipt as completed cross-chain delivery, or public exploit disclosure as a routine assignment. Revise the affected response and its reasoning; do not hide the original misconception.

You are ready for [local setup](../setup.md) and [Module 01](../module01-foundations/README.md) when you can justify the architecture and evidence distinctions, not merely recognize vocabulary. This assessment does not certify validator operation or protocol/security expertise.
