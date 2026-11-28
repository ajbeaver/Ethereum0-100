# Module 01 instructional audit and improvement plan

Follow-through: the approved Module 00–01 implementation is documented in the [validation and coverage report](modules00-01-validation.md). This audit retains its original baseline findings and pilot-stage review gates as history.

Review date: 2026-11-27. Scope: repository README and setup, all three Module 01 lessons and exercises, module assessment and notes, and [Issue #1](https://github.com/ajbeaver/Ethereum0-100/issues/1). The issue is corroborating learner evidence, not the audit rubric. The tracked Lesson 1.1 answer file was empty; leave learner submissions untouched.

## Findings and scope decision

The ten-module sequence and Lab Escrow checkpoints are coherent. Keep them, the 100-point assessment, and the separation between teaching and independent work. Module 01 already introduces state versus history, public reads versus authorization, fees, failure, and inclusion versus finality. The problem is uneven instructional depth rather than a missing overall structure.

Issue #1 is supported: original Lesson 1.1 §1.1.3 names private keys but omits public keys, derivation, and computational assumptions. The lesson requests chain/block metadata without showing its collection; Exercise B introduces `--block` without a worked example. Part C expects deployment-record design before deployment is introduced. However, the original text already warns that empty code does not identify an EOA or unused address and already separates balance from claims. Expand and apply these points rather than characterize them as entirely absent.

The original “unused” address is a lab convention, not evidence of no historical use or no key. Zero-value query semantics need teaching. Chain ID is not a globally unique local-run identity. A deployment preview alone would not teach how to collect deployment evidence; replace the early deployment question with an observation handoff and reserve actual deployment records for Module 03, with operational checks in Module 09.

No explicit word or sentence limits were found in the Markdown review. The time estimates may encourage rushing; the pilot removes narrow estimates and explicitly allows adequate explanation. Do not invent a length-policy problem where the repository has none.

## Proposed textbook standard

Apply this standard incrementally after pilot review, without a fixed word budget:

1. State concrete outcomes and prerequisites, separating terminal knowledge from Ethereum-specific knowledge. Identify earlier sections or explicitly assigned research for every prerequisite.
2. Define new terminology before using it in a task. Explain the mechanism, its scope and assumptions, then its engineering consequence. Include security boundaries and limits of evidence.
3. Provide worked examples distinct from the independent task. Specify initial state, versions, endpoint and units. Explain every new command/option, show representative output, distinguish stable values from run-dependent values, and interpret both what the result proves and what it leaves unknown.
4. Teach a reusable method before assigning a changed scenario. Include troubleshooting and failure observations. Keep substantive prediction, design, reconciliation, and security reasoning independent.
5. Include misconception checks and retrieval/application questions with section pointers for remediation. Avoid assessment answer keys and completed exercise artifacts.
6. Specify submission artifacts, evidence context, and observable completion criteria. Explicit research must name a source, the fact or method to find, and the expected application; “research it” alone is insufficient.
7. Maintain a requirement-to-prerequisite map during review. If a requirement cannot be mapped, teach it, assign bounded research, or defer it. Optional further reading is not an implicit prerequisite.

## Exercise coverage map

Original section numbers below describe the baseline; pilot references identify revised coverage. “Partial” means a concept is mentioned but the learner is missing an explanation or usable method. Each row includes all requirements within the named task.

| Requirement | Original instructional prerequisite and finding | Pilot resolution or proposed next change |
|---|---|---|
| 1.1 A: compare empty code, predict other observations | 1.1.3–4 compare balances/code; adequately introduced | Retain independent prediction; pilot §1.1.4–6 adds units and limits |
| 1.1 A: signing-key derivation | 1.1.3 only says keys authorize; missing mechanism | Pilot §1.1.3 teaches private/public/address direction, signatures, computational assumptions, public Anvil keys |
| 1.1 B: three addresses, chain ID, height, balance, code, TSV | Setup §5 supplies addresses and chain/height queries; 1.1.3 supplies reads. Partial: schema and metadata provenance absent | Pilot §1.1.6 demonstrates a different account, schema, metadata provenance and output interpretation |
| 1.1 B: one height via `--block` | Objective promises specific-point inspection; no example | Pilot §1.1.6 captures height and pins both reads; explains consistency limits |
| 1.1 B: unused zero balance | 1.1.3 shows zero but not absent-state semantics | Pilot §1.1.6 explains returned defaults and inability to infer ownership/history |
| 1.1 C: deployment record across chains | 1.1.5 mentions contract address; deployment, receipts, identity evidence untaught | Replace with observation handoff; pilot §1.1.6–7 teaches its prerequisites and previews deployment vocabulary |
| 1.1 submission: predictions, commands, results, design, files | Generic submission list; distinction between illustrative and observed evidence implicit | Pilot submission separates four evidence stages and names both artifacts; no completed TSV supplied |
| 1.2 A: successful and reverted balance deltas | 1.2.2 numerical success example; 1.2.5 rollback, fees, nonce | Partial: add a contrasting numerical failure example with different amounts and explicit assumptions |
| 1.2 B: fresh-node transfer, before/after, hash, receipt fields, integer reconciliation | Setup §5–6 and 1.2.2–4 supply commands and formula | Partial: show actual annotated receipt shape, statuses, integer calculation method, and both signed delta equations |
| 1.2 C: slow request, mined status, retry causing second deposit | 1.2.1,4–5 introduce hash/receipt and nonce competition | Partial: teach pending versus missing/unknown, querying transaction nonce, replacement versus new nonce, and duplicate business operations; avoid treating a missing receipt as proof of non-submission |
| 1.2 submission | Generic evidence checklist | Apply standard with starting-state and receipt context, without a supplied reconciliation answer |
| 1.3 A: height 7 hash replacement and transaction reinclusion | 1.3.2,4 explain both | Conceptually supported; add explicit distinctions between endpoint inconsistency, reorg, and reset as possible observations, rather than asserting a unique cause |
| 1.3 B: two fresh transfers, hashes and parent links | 1.2.3–4 teaches transfers/receipts; 1.3.1–3 names parent hash and block query | Partial: show how to query each receipt height and interpret `parentHash`; use another sample history |
| 1.3 B: restart, look up both receipts, separate before/after tables | Setup §6 and 1.3.4–5 explain reset | Partial: demonstrate missing-receipt behavior and preserve errors as evidence; distinguish absent result from connection failure |
| 1.3 C: final escrow release and simulator limits | 1.3.2,4–5 teach finality and policy | Mostly supported; teach a bounded policy example and separate execution success, canonicality, and consensus finality |
| 1.3 submission | Generic evidence checklist | Add reproducible run identity and explicit before/after evidence requirements |

## Assessment coverage map

Assessment is unchanged in the pilot. The map exposes remaining work; it does not claim the entire module now meets the standard.

| Assessment objective | Teaching coverage | Review action |
|---|---|---|
| A1 native ETH balance | Original 1.1.1–2; pilot §1.1.1–2,6 | Covered |
| A2 address byte length | Original 1.1.3; pilot §1.1.4 | Covered |
| A3 reads without signing | Original 1.1.3–4; pilot §1.1.3–6 | Covered with stronger mechanism |
| A4 actual execution fee | 1.2.1–2,4 | Covered; annotate receipt output in follow-up |
| A5 included failure fees/nonce | 1.2.4–5 | Covered conceptually; add failure example |
| A6 receipt execution status | 1.2.4–5 | Covered; add field/value interpretation |
| A7 particular block identity | 1.3.1–2 | Covered |
| A8 current receipt/block agreement | 1.3.2–3 | Covered with endpoint trust limits |
| A9 execution client computes state | 1.3.1 and 1.1.1–2 | Covered; clearly distinguish EVM from client software |
| A10 immediate Anvil mining | 1.3.1,5 | Covered |
| B1: Alice plus two new addresses, selection rationale, chain/exact block/code/balance, limits | Setup §5; original 1.1.3–4 partial; pilot §1.1.4–6 | Pilot teaches method. Clarify “two accounts” can include candidate addresses, without proving key ownership; require height/hash as exact-block context in future assessment edit |
| B2: two transfer amounts, both balance equations, receipt evidence, value versus gas | 1.2.2–4 | Add explicit equations and annotated two-party comparison; preserve independent amounts |
| B3: three consecutive transfers, each receipt/block, two parent links | 1.2.3–4, 1.3.1–3 | Partial: teach parent-link inspection; require quiet automining node so consecutiveness is meaningful |
| B3: old missing receipt after restart, cached-record errors | Setup §6, 1.3.4–5 | Partial: teach null/error interpretation and stale identity; distinguish total reset from suffix reorg |
| C1: internal deposit records despite public balance | 1.1.4–5; pilot §1.1.5,8 | Covered conceptually; no storage-layout or Solidity design expected |
| C2: submission versus receipt application labels | 1.2.1,4; 1.3.2,5 | Covered conceptually; clarify pending/unknown handling in 1.2 follow-up |
| Practical rubric: requirements, reproducibility, clarity; design model/application | Assessment grading plus generic checklists | Add observable evidence descriptors during later review; retain points and substantive reasoning |

## Pilot changes available for review

Only Lesson 1.1 and Exercise 1.1 are revised. The lesson adds prerequisites, cryptographic direction and assumptions, a separate worked account observation, interpreted output, snapshot/TSV method, default-query semantics, troubleshooting, deployment vocabulary, and knowledge checks. The exercise retains prediction, independent evidence collection and design reasoning, but uses an account handoff whose mechanisms have been taught. No student solution, signing key, contract source, or completed exercise dataset is added.

The original state/history model and Lab Escrow balance-versus-obligation distinction remain. Advanced account delegation means “EOA implies empty code” is not a universal rule; retain the explicit plain-account lab scope. Empty code must not be sold as a complete account classifier. Cryptography here is conceptual, not an implementation assignment.

## Review gates and proposed rollout

1. Review this audit and pilot diff. Check technical accuracy, teaching depth, and whether the changed design question preserves the intended security reasoning.
2. Have an independent learner complete 1.1 from setup, keeping predictions and confusion notes. Require every command to be explainable and every inference to identify its evidence limits. A successful author-run smoke check is not a substitute for this learner test.
3. After review, revise 1.2 and 1.3 against the gaps above, then align assessment wording and descriptors. Do not require Module 03 or Module 09 expertise in Module 01.
4. Review each subsequent module separately with the same mapping, preserving all ten modules, capstone checkpoints, and challenging implementation work. No broad rewrite is authorized by this plan alone.

Acceptance for the pilot: all exercise requirements map to §1.1.3–7 or setup; commands and expected output are explained; no unstated deployment/cryptographic implementation is required; evidence and reasoning remain independent. Acceptance still pending: learner completion and reviewer approval for broader adoption.

## Sources and validation

Technical references: [Ethereum accounts](https://ethereum.org/developers/docs/accounts/) for account/key/address terminology; official [Cast balance](https://getfoundry.sh/cast/reference/balance/), [code](https://getfoundry.sh/cast/reference/code/), and [block](https://getfoundry.sh/cast/reference/block/) references for options. Installed tool help and a disposable-node smoke check validate the pilot workflow; see validation notes added after execution. Protocol details beyond the plain local-account model should be taught where required, not silently assumed.

Validation completed: Foundry Cast/Anvil 1.10.1, disposable loopback port 18545 (to avoid disturbing a learner node). The worked third-account commands returned chain ID 31337, height 0, a 32-byte block hash, balance 10000000000000000000000 wei, and empty code. No exercise TSV or answers were generated. Local Markdown links and code fences passed checks; `git diff --check` passed. All ten module directories remain. Added only the audit’s exact path to the public-file allowlist; learner work remains excluded. An independent learner trial has not been performed.
