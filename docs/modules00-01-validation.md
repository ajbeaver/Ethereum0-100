# Modules 00–01 implementation: coverage and validation

Historical first implementation report. The later comprehensive rewrite adds block-formation labs and a real-block case; consult the [current course-wide report](course-wide-coverage-and-validation.md) for those changes.

Completed 2026-11-27. This records actual implementation and checks, not another proposed curriculum plan. Four substantial orientation lessons, four separate exercises, the orientation assessment/index/source packet, expanded Foundation lessons 1.2/1.3, revised exercises/assessment, and entry-point navigation are implemented. Lesson 1.1 retains the approved instructional baseline with a named production account-delegation exception. Modules 02–10 are unchanged.

## Exercise prerequisite audit — Module 00

Each row maps a required task to teaching before independent work. Sources are explicitly bounded in the exercise and [source packet](../module00-orientation/sources.md); the packet supplies dated-baseline fallback descriptions when public services fail. No exercise requires unstated software installation, protocol implementation or public posting.

| Requirement | Instructional prerequisite / assigned research | Audit finding |
|---|---|---|
| 0.1 A: read versus authority, unsupported UI result | 0.1 §1–2 and worked journey §4 | Distinctions and example taught; different donation scenario remains independent |
| 0.1 B: map all ecosystem actors and arrows | 0.1 §3 roles, §4 diagram and boundary method | Each required role defined before mapping |
| 0.1 B: controlling party, expected guarantee, contradictory evidence | 0.1 §4 worked wallet/provider boundary | Method taught, learner selects boundaries |
| 0.1 B: node/validator and explorer limits, cited checked fact | 0.1 §3/6; architecture source's role sections | Bounded external verification with fallback and source-note method |
| 0.1 C: rollup/bridge/upgrade roles, partial completion and availability | 0.1 §5 | Terms and staged trust boundaries taught; no particular L2 or production transfer required |
| 0.1 submission: predictions, map, source note, revised conclusions | 0.1 §6 and exercise completion criteria | Observations and conclusions separated |
| 0.2 A: capacity/pricing/value prediction | 0.2 §5; 0.1 resource/transaction concepts | Conceptual prediction, no premature fee derivation |
| 0.2 B: original problem, decision, benefit/limitation, causal reasoning | 0.2 §1/4 worked analysis; assigned 1559 Motivation/Rationale | Method and exact source scope provided |
| 0.2 B: activation versus motivation, source context, UI/cost consequence | 0.2 §5/9 and London source assignment | Source roles and consequences introduced |
| 0.2 C: Merge or account transition, old assumption | 0.2 §6/8–9 and linked primary reference | Choice confined to taught cases; access fallback stated |
| 0.2 submission: causal/source notes, not chronology | 0.2 §1/9 and exercise instructions | Requirements explicit; no answer length cap |
| 0.3 A: Final/testnet inference limits | 0.3 §1/4 | Document and deployment axes taught |
| 0.3 B: mechanism, scope, maturity, deployment, revision/date, uncertainty, impact | 0.3 §2/4–6, worked investigation §5; pinned 7702/7732 and upgrade evidence | Different worked mechanism; bounded independent comparison |
| 0.3 B: four config fields, finite epoch versus sentinel | Source packet capability section explains epoch and config semantics | No timestamp math or consensus implementation assumed |
| 0.3 B: security topic and bounded next question | 0.3 §2/7; assigned security headings | Does not require auditing an entire design |
| 0.3 C: fixed/current comparison, changes and evidence needed | 0.3 §7; source packet access policy | Date conflicts and inaccessible current status handled explicitly |
| 0.3 submission: predictions, source observations, classifications and limits | Exercise and 0.3 §5/7 | No copying register as fresh evidence |
| 0.4 A: fair debate, shared goal, relay trust versus market structure | 0.4 §2–3; assigned discussion posts 2–3 | Vocabulary and argument-analysis method precede research |
| 0.4 B: test-generator/fork-choice concern and evidence strength | 0.4 §1/3; packet's exact call 137 passage plus definitions | No unspecified meeting search or test-generator implementation |
| 0.4 A–B: author/date/passage/revision/current-status limits | 0.3 §2/7; 0.4 §1–3 | Historical discussion is not activation evidence |
| 0.4 C: project navigation and scoped local contribution | 0.4 §4–5; fixed execution-apis purpose/workflow | Audience, expected/observed, inspection/reproduction, checks and uncertainty taught |
| 0.4 C/submission: disclosure, public versus private, no unrun-check claim | 0.4 §6; exercise instructions | Optional public participation; local draft sufficient |

## Exercise prerequisite audit — Module 01

| Requirement | Teaching prerequisite | Audit finding |
|---|---|---|
| 1.1 A: funded versus empty-code observations and signing-key derivation | 1.1 §3–6 | Forward derivation, security assumptions, public Anvil keys and observation limits taught |
| 1.1 B: three TSV rows, field provenance and literal tabs | 1.1 §4–6; setup account selection | Schema shown without completed exercise data |
| 1.1 B: one height, code/balance, chain/run/hash/version evidence | 1.1 §6 fixed-block example and troubleshooting | All new commands/options and outputs interpreted |
| 1.1 B: zero defaults, predictions/discrepancies | 1.1 §5–6 | Returned values distinguished from history/key claims |
| 1.1 C: different chains, reused accounts/IDs, handoff verification limits | 1.1 §6–7 | Design stays at observation level; no deployment evidence collection assumed |
| 1.1 submission | 1.1 §6 and exercise four-stage instructions | Two named artifacts; no implementation/source requested |
| 1.2 A: success/failure signed deltas, same hypothetical gas, nonce | 1.2 §2–3,5 | Worked integer success and failure records; hypothetical assumptions explicit |
| 1.2 B: fresh state, fee caps, submit once, transaction fields | Setup; 1.2 §1–4 | New options, type-2 scope, field meanings and output shape taught |
| 1.2 B: receipt fields, fixed balances/nonces/block identity | 1.2 §3–4 | Capture and reconciliation method demonstrated with different amount |
| 1.2 B: actual fee, integer equations, value/work distinction | 1.2 §2–4,7 | Both signed equations and confounders explained |
| 1.2 C: timeout, unknown receipt, advanced nonce, duplicate deposit | 1.2 §5–6 | Missing evidence and business identity explicitly taught |
| 1.2 C: rebroadcast/replacement/new nonce, read-only investigation | 1.2 §6 commands and scenario | No actual replacement or deposit implementation required |
| 1.2 submission/troubleshooting | 1.2 §7 and exercise artifact checklist | Captured versus unperformed evidence distinguished |
| 1.3 A: changed height hash, possible causes and reinclusion | 1.3 §1–3 | Reorg not assumed as sole cause |
| 1.3 B: two transfer receipts, transaction membership, full block evidence | 1.2 §4; 1.3 §3–4 | Explicit field lookup, list membership and separate heights taught |
| 1.3 B: second-parent/first-hash, first-parent/genesis, unexpected blocks | 1.3 §3–4,7 | Parent arithmetic and quiet-chain assumptions taught |
| 1.3 B: preserve run A, reset only node, raw null/nonpolling human lookup | Setup reset; 1.3 §6 | Commands and missing/error interpretations demonstrated |
| 1.3 B: reused ID/account ambiguity and no new sends | 1.3 §6 | Identical signed-hash reuse and genesis-identity limitation stated |
| 1.3 C: labels, consensus evidence, descendants versus finality, simulator limits | 1.3 §2/5 | Worked policy and vocabulary precede independent design |
| 1.3 submission | 1.3 §4/6–7 and exercise instructions | Separate run tables and raw evidence required |

## Assessment coverage audit

| Assessment objective | Teaching and preparatory exercise |
|---|---|
| Module 00 A: architecture, four boundaries, indexed-evidence limit, L2 extension (25) | 0.1 §1–6; Exercise 0.1 |
| Module 00 B: Merge/blob-sampling causal comparison, obsolete/relevant distinctions (20) | 0.2 §1/6–9; Exercise 0.2's method |
| Module 00 C1: four claim/evidence categories (12) | 0.3 §1/4/7; Exercise 0.3 |
| Module 00 C2: later activation detection (10) | 0.3 §2/5–7; fixed source packet and Exercise 0.3 |
| Module 00 C3: requirement/security question scope (8) | 0.3 §2–3/7; bounded EIP reading in Exercise 0.3 |
| Module 00 D: governance, historical evidence, contribution and disclosure (25) | 0.4 §1–6; Exercise 0.4 |
| Module 01 A1–3: key model, state limits, network/snapshot metadata (9) | 1.1 §3–6; Exercise 1.1 |
| Module 01 A4–6: fee terms, failure, uncertain evidence (9) | 1.2 §1–6; Exercise 1.2 |
| Module 01 A7–8: block identity/parent, receipt agreement (6) | 1.3 §1/3–4; Exercise 1.3 |
| Module 01 A9–10: client roles, depth/finality and simulator limits (6) | 1.3 §2/5; 0.1 architecture; Exercise 1.3 |
| Module 01 B1: new three-account snapshot (10) | 1.1 §6; Exercise 1.1; explicitly selected fourth/fifth addresses |
| Module 01 B2: two independent value reconciliations (15) | 1.2 §2–4/7; Exercise 1.2 |
| Module 01 B3: three transfers, two links, reset evidence (25) | 1.3 §3–4/6–7; Exercise 1.3's two-transfer method generalized |
| Module 01 C1: balance versus obligations (10) | 1.1 §5/8 and Lab Escrow connection |
| Module 01 C2: uncertain request through irreversible fulfillment policy (10) | 1.2 §5–6, 1.3 §2–6; both exercises' design reasoning |

Each assessment totals 100 and gives per-component criteria/partial credit. Both specify remediation for category errors rather than relying only on a score. Neither publishes an answer key or implements an independent task for the learner.

## Executable-example validation

Environment: macOS shell, Foundry Cast/Anvil/Forge 1.10.1, commit `7c15a1dd0ca75f2b4d6d7961ac55aacbe5cf6378`, Python 3.15.2 executing the Python 3.12+ compatible arithmetic. A separate Anvil process bound to `127.0.0.1:18545` was created and terminated for these checks; no learner node or public network was used. Lesson commands use the course's normal port 8545. Tests substituted only the isolated endpoint and account placeholders.

Executed the Markdown Bash blocks with actual disposable accounts and state, including the existing 1.1 reads. Checked outcomes independently through JSON-RPC:

- 1.1 returned chain ID 31337, height 0, a real block hash, default positive balance and empty code for the sample account. Pinned balance/code options worked.
- 1.2 arithmetic printed fee `42000000000000` and signed deltas `-3042000000000000 3000000000000000` for the numerical example.
- 1.2 local send produced type 2, empty input, value 0.003 ETH, success, 21,000 gas and actual fee 42,000,000,000,000 wei on this run. Both integer balance equations and nonce 0→1 matched. Explicit fee-recipient lookup and latest/pending/receipt inspection commands worked. The matching illustrative price in this run is not a fixed expected-price guarantee.
- 1.3 captured receipt height, full block, transaction membership, hash and parent-hash fields. Shell parent arithmetic selected genesis as expected for height 1.
- A new quiet run's two transfers yielded adjacent blocks with matching receipt/block identities and a valid second-parent/first-hash relationship.
- `latest`, `safe` and `finalized` queries returned simulator records. This validates command availability on this Anvil version, not production finality.
- After a full node reset and before new sends, old raw receipt/transaction results were `null`; the nonpolling human receipt lookup returned not found with exit status 1, matching the taught distinction from status 0.
- A test-only reverting EVM fixture independently confirmed included status 0, fee-only sender loss, value rollback and consumed sender nonce. The fixture and validation script stayed in a temporary directory; no contract source, exercise implementation or completed student artifact was added to the repository.

The 30,000-gas numerical failure record is explicitly hypothetical; it is not the measured gas cost of the test-only fixture. Module 00 contains browser/source-analysis examples rather than executable labs. No upstream project builds, validator operation or mainnet activation measurements were claimed.

## Markdown, source, navigation and terminology checks

Checked 301 local file links/heading fragments across 98 public course Markdown files, balanced code fences, table column structure in changed files, expected 4+3 exercise counts, exact public-file allowlist entries and `git diff --check`. Compared Modules 02–10 against the pre-implementation commit to ensure no content changes. Root entry → Module 00 → setup → Module 01 → Module 02 is connected; the separate advanced roadmap is linked without implementation changes to its topics.

Checked 58 external URLs referenced by the instructional files/source packet; all resolved with HTTP 200 after retrying two transient DNS failures at Foundry. Verified fixed EIP-1559/7702/7732 revisions and 7702 Final / 7732 Last Call headers. Fixed meeting/config/contribution links were fetched. External fragment semantics are supported by the inspected named headings, but HTTP status alone cannot certify future availability or every site's fragment rendering.

Terminology review explicitly distinguishes account/wallet/signer, hash/signature, value/gas/price, rejected/included-failed/missing, transaction identity/business request, inclusion/canonicality/depth/finality, document status/network deployment, and reset/reorg. Introductory plain-EOA scope includes the named 7702 exception. Worked examples use different scenarios/amounts from independent tasks.

## Remaining limits and assumptions

No unstated prerequisite was identified for a required Module 00–01 task in this audit. An independent learner usability trial has not been performed; thorough author checks cannot establish that every explanation will be understood on first reading. Preserve and use learner confusion notes for targeted revision.

Commands were run on the stated Foundry version and one operating environment, not every supported Linux/WSL/toolchain combination. Installed help and troubleshooting directions cover formatting differences. Production finality, source honesty, L2 assumptions and future activations remain matters for chain/version-specific evidence, not conclusions from this local lab.

Roadmap sources and statuses can change. The fixed source packet supports a reproducible dated investigation; current claims must be rechecked, and inaccessible current status must be labeled unverified. Advanced cryptographic, validator and protocol implementation remains explicitly outside this phase. The earlier audit/plan documents remain historical records, with links to this completed implementation.
