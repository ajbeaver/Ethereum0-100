# Module 07 — Final assessment

**Scope:** Lessons 7.1–7.3 and their exercises. **Total:** 100 points.

Use a new disposable local project for each independent assignment, preserving earlier coursework. Complete the lessons/exercises first. Keep predictions, reasoning, source/tool revisions and commands/results in `assessment-answers.md`; store source/tests in the named assignment folders. No public transactions, live exploits or upstream posts are required. There is no arbitrary answer-length limit.

## A — Explain the mechanisms (30 points)

Answer ten questions. Each earns 1 point for a correct distinction and 2 for a justified mechanism/evidence limit; a bare term earns at most 1. These are new explanations, not a request to paste the textbook.

1. Where is an ERC-20 balance stored relative to native ETH? Prerequisite: 7.1 §1.
2. Which owner/spender authority does transferFrom consume, and can the recipient differ? Prerequisite: 7.1 §2–3.
3. How many base units represent 2.5 tokens with six decimals, and why keep integer accounting? Prerequisite: 7.1 §1.
4. What information identifies an NFT and why is balanceOf insufficient? Prerequisite: 7.2 §1.
5. Which token-specific/operator authority remains after an ownership change? Prerequisite: 7.2 §2.
6. What does onERC721Received accept, and what does its selector not prove? Prerequisite: 7.2 §3–4.
7. Why can a stable proxy address expose changed behavior? Prerequisite: 7.3 §4.
8. What goes wrong when requested deposit amount exceeds actual receipt? Prerequisite: 7.3 §1–2.
9. Why does Lab Escrow deliberately support native ETH only? Prerequisite: 7.3 §5.
10. What assumptions remain after SafeERC20 accepts a transfer call? Prerequisite: 7.1 §4,7.3 §1/3.

## B — Independent practice (50 points)

### B1 — Independent spender authority (10 points)

In `assignment01/`, extend your own finite-allowance ledger from Exercise 7.1 with one owner, two spenders and two recipients. Test separate allowances, replacement and delegated transfers to different recipients, including an excessive rejected spend with unchanged state. Analyze a possible old-allowance-before-replacement ordering without claiming it is safe merely because your deterministic test used one order. Prerequisites: 7.1 §1–5 and 6.2 ordering.

### B2 — Receiver acceptance policy (15 points)

In `assignment02/`, use the pinned OpenZeppelin ERC-721 implementation from 7.2 and implement your own receiver that accepts one chosen ID and rejects another. Verify a safe transfer for each, correct hook caller/operator/ID, and unchanged ownership after rejection. Retain implementation/dependency revisions and a focused callback trace. Distinguish this receiver policy from malicious-callback protection. Prerequisites: 7.2 §1–5,7.1 §3 setup; the textbook demonstrates separate unconditional receivers, not your selective receiver.

### B3 — Failure-convention integration (25 points)

In `assignment03/`, build a local dependency double with ordinary successful, false-return and reverting transfer modes. Implement a caller that grants a depositor credit only after a supported successful operation, using explicit return checking or the pinned SafeERC20 wrapper. Prove no credit/assets/liabilities are incorrectly committed after either failure, and prove the ordinary successful case remains usable. State what this does not establish about fee-taking, rebasing, callbacks or dishonest balance reporting. Submit `support-policy.md` with address/network/version and upgrade/freshness assumptions for a hypothetical dependency. Prerequisites: 7.3 §1–5,7.1 §4 and Module 05 testing.

## C — Applied design reasoning (20 points)

1. Why should a deposit request identify token address and network alongside its integer amount and display scale? Explain one wrong-asset failure.
2. How would an NFT custody service distinguish three distinct IDs from three fungible base units, and which callback/authority checks must surround a safe transfer?

Each design answer is worth 10 points: 6 for an accurate model and 4 for applying it to the scenario, with explicit assumptions.

## Grading and remediation

| Component | Points |
|---|---:|
| Knowledge |30|
| B1 |10|
| B2 |15|
| B3 |25|
| Design reasoning |20|
| Total |100|

For each practical assignment, retain the course's 60% requirements, 30% reproducible evidence, 10% clarity weighting. Requirements include the stated positive and negative cases and meaningful state assertions; evidence includes versions, starting state, actual commands/output and discrepancy interpretation. A claimed check without output does not earn evidence credit. Correctly diagnosing a failed run can earn reasoning credit but cannot replace the required successful behavior demonstration.

90–100: mastered. 75–89: passed with targeted revision. Below 75: revisit the named prerequisite and repeat the relevant task. Regardless of total, correct dangerous category errors such as treating any revert as authorization proof, zero useful fuzz actions as coverage, a library interface as honest accounting, or local tests as a production security audit. Do not submit real keys or publicly publish exploit details.

**Status:** Not submitted
