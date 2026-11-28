# Modules 05–07: instructional coverage and executed checks

Implemented and checked 2026-11-27. This report records the completed rewrite, not future lesson outlines. Nine lessons now provide explicit prerequisites, mechanisms, distinct worked demonstrations with outputs/interpretation, security and evidence limits, troubleshooting, knowledge checks and ecosystem references. Independent exercise artifacts remain student-created and separate. No existing learner answers or projects were changed.

## Cross-module dependencies

The prior exercise artifacts are explicit: GatedMeter from 3.3 has constructor(operator), overwrite(reading), reading(); LocalCredits from 4.2 has deposit() payable, withdraw(recipient), credit(owner); TimedRecord from 4.3 has open(payee,amount,deadline), release(id), refund(id), lookup(id), with payer=msg.sender and Missing/Active/Released/Refunded states. Exercises direct learners to copy their own artifacts into new projects, preserving originals; where missing, they restate the bounded interface and point to the earlier taught construction. No task depends on an unspecified SharedCredits file.

Module 05 introduces the complete test-library/runner workflow before requiring tests, uses independent demonstration contracts, and teaches partial-credit withdrawal semantics before its assessment requests that extension. It teaches handler targets/ghost models and action-count interpretation before requiring an invariant campaign. Module 06 teaches all callback/guard, accounting and disclosure mechanisms before its independent multi-user security fixtures. Module 07 installs a pinned established library and demonstrates its behavior before assessment tasks use it.

Core compiler 0.8.30 and EVM targetCancun remain reproducible choices, not claims about current mainnet's latest fork. These modules use in-process Forge tests; Anvil/RPC availability is not a hidden test prerequisite.

## Exercise coverage map

| Required work | Teaching prerequisite | Independence/evidence check |
|---|---|---|
|5.1 A: isolated state and one-call prank prediction |5.1 §1–4 |Different contract/task than LimitBox example |
|5.1 B: project creation, pinned library, configuration |5.1 §2 |Initialization uses --no-deps to avoid unpinned default install |
|5.1 B: authorized/unauthorized update, exact error and preserved reading |5.1 §3–4;3.3 authorization |Independent GatedMeter test; known API restated |
|5.1 B: fixture independence, focused run/versions |5.1 §3/5 |Expected state independent of test order |
|5.1 C/submission: intended rejection versus incidental failure, test limits |5.1 §4–5 |Predictions/output/interpretation retained |
|5.2 A: inner failure versus outer translated error |5.2 §1–2 |Complete worked call tree teaches frame semantics |
|5.2 B: fund credit, rejecting recipient, failed then successful withdrawal |5.1 actor/balance controls;5.2 §2/4;4.2 |Independent LocalCredits fixture/API and fallback construction specified |
|5.2 B: precise outer error, per-operation credit/assets/recipient checks |5.1 §4;5.2 §2–4 |No broad-revert-only completion |
|5.2 B: focused trace and annotated frame path |5.2 §2–3/5 |Full output separated from concise interpretation |
|5.2 C: whether recipient reached, need for later recovery |5.2 §3–5 |Mechanism and evidence limits taught |
|5.3 A: total versus wrong-owner credit property |5.3 §4 |Independent per-user model required |
|5.3 B: two positive bounded deposits, fund actors, withdraw/full credit checks |5.1 §4;5.3 §2/4 |Explicit LocalCredits interface from prior exercise |
|5.3 B: deterministic boundary tests |5.3 §2–5 |Chosen domain justified, no vacuous exclusions |
|5.3 B: handler, expected credits, target selectors, per-action checks |5.3 §3 complete source and §4 transfer to vault |Textbook counter arithmetic differs from exercise ETH accounting |
|5.3 B/C: action/revert counts, meaningful successful cases and campaign limits |5.3 §3–5 |Run/depth/targets cannot substitute for coverage reasoning |
|6.1 A: duplicate claim/payment and nested versus concurrent execution |6.1 §1–2 |Attacker and unrelated assets explicitly separated |
|6.1 B: vulnerable two-depositor vault and bounded callback receiver |6.1 §2 full analogous single-refund source/trace;Module 05 tests |Exercise multi-user ledger not supplied by demonstration |
|6.1 B: fixed CEI/nested-entry policy, one payment, honest claim and totals |6.1 §3–4 |Separate versions, independent loss assertions |
|6.1 B: normal contract recipient and failure recovery |6.1 §4–5;5.2 §4 |“Reject everything” cannot count as a fix |
|6.1 C/submission: other entries/shared state and local evidence |6.1 §3–5 |Callback-wide invariant review required |
|6.2 A/B: sender/origin/relay and matrix |6.2 §1–2;Module 03 callers |Relay demonstration source and exact controlled caller/origin test method |
|6.2 B: payer/outsider/relay across release/refund, exact deadline and unchanged state |6.2 §5;5.1 §3–4;4.3 |Each guard arranged independently; API/state restated |
|6.2 C: owner-selected recipient and per-user failure isolation |6.2 §3 |Delivery authority separated from credit ownership |
|6.2 C: opposite orders/nonce scope |6.2 §4 |No advanced builder economics or live experiment required |
|6.3 A: B/A/C arithmetic, failure and surplus |6.3 §1–2 worked table |Different amounts from worked example |
|6.3 B: transitions/authority, active records and terminal guard |6.3 §1–3;Module 04 state machines |Smaller independently specified fixture, not complete escrow solution |
|6.3 B: mutant missing decrement and corrected version |6.3 §3;5.3 models |Shows test catches specific regression rather than weakening assertion |
|6.3 B: recipient/per-user/totals/repetition/failure/unsolicited balance |6.3 §2–4;5.1 cheatcodes |Checks ownership and aggregates, not only assets |
|6.3 C: review finding, limitations and private reporting |6.3 §5–6 |No public exploit or disclosure required |
|7.1 A/B: finite allowances, spender/recipient, replacement |7.1 §1–2/5 |Explicit simplified fixture mechanics |
|7.1 B: independent ledger/tests, separate spender authority, rejected unchanged state |7.1 §3/5;Module 05 |OZ demonstration does not supply learner's ledger implementation |
|7.1 B: bounded normative-source extraction and omitted features |7.1 §5;ERC-20 Methods assigned |No unsupported “production compliant” label |
|7.1 C: false returns and wrapper limits |7.1 §4 |Return convention distinguished from economic behavior |
|7.2 A/B: ID identity, approvals, ownership changes and counts |7.2 §1–2 |Independent ownership fixture, omissions documented |
|7.2 B: rejecting receiver test design |7.2 §3 full hook/test demonstration |Implementation optional here, assessed later after teaching |
|7.2 C: selector acceptance versus malicious callback/custody |7.2 §4–5;6.1 |Per-ID obligations distinguished from fungible totals |
|7.3 A/B: fee/delta arithmetic, strict versus observed receipt |7.3 §1–2 worked different amount/source |Independent caller accounting/rollback required |
|7.3 B: another user's credit and ordinary success |7.3 §2–3/5;5.1/5.3 |Reject-all caller cannot pass |
|7.3 B: balance/rebase/callback/upgrade assumptions, proxy/oracle evidence |7.3 §1/4–5 |Conceptual dependency review, no untaught proxy implementation |
|7.3 C: interface versus behavior/test/source checks |7.3 §3/5;7.1 §4 |Optional exact pinned wrapper source is bounded |

All exercises explicitly identify submission files, retained predictions and evidence. Source implementations remain independently built; no exercise answer key or completed submission is added.

## Assessment coverage map

The 100-point structure is preserved in each module: A 30, B1=10, B2=15, B3=25, C 20. Practical grading retains 60% satisfying requirements,30% reproducible evidence,10% clarity; design grading retains 6 model/4 application per question. Knowledge questions now require brief explanations rather than recognizing answer letters. Module 05's premature settled-escrow knowledge questions were replaced with handler/model/coverage distinctions taught before security accounting; the score structure did not change.

| Assessment objective | Taught prerequisite / preparation |
|---|---|
|05 A1–3: setup, prank, precise rejection |5.1 §1–4;Exercise 5.1 |
|05 A 4–6: trace, error forms/source/frame limits |5.2 §1–5;Exercise 5.2 |
|05 A 7–10: fuzz counterexample, sequences, independent handler, solvency |5.3 §1–5;Exercise 5.3 |
|05 B1: independent two-recipient operator registry/tests |5.1 §1–5 andModule 03 mapping/authority |
|05 B2: wrong caller/time paths, selectors, call context and preserved state |4.3;5.1 §3–4;5.2 §1–5 |
|05 B3: partial withdrawals, model/fuzz/handler, successful and rejecting cases |5.3 §1–5 especially explicit partial-withdrawal rule §4;5.2 §4 |
|05 C1–2: broad-revert regression and reached-recipient/recovery evidence |5.1 §4;5.2 §2–5 |
|06 A1–3: callback/CEI/attack funds |6.1 §1–3;Exercise 6.1 |
|06 A 4–6: relay authority, DoS and isolation |6.2 §1–3;Exercise 6.2 |
|06 A 7–9: accounting, ownership/totals, surplus |6.3 §1–4;Exercise 6.3 |
|06 A 10: order dependence versus reentry |6.2 §4;6.1 §1 |
|06 B1: two wrappers, shared nested-entry policy, single payment and honest user |6.1 §2–5;5.1/5.2 tests/traces |
|06 B2: two owners, rejecting recipient, recovery and no foreign-credit authority |6.2 §1–3/5;5.2 §4 |
|06 B3: independent transitions, per-user/totals, mutant and bounded finding |6.3 §1–6;5.3 model/mutation method |
|06 C1–2: callback exploit preconditions, matrix/liveness/ordering and reporting |6.1–6.3 |
|07 A1–3: ETH/token units, roles and decimals |7.1 §1–3;Exercise 7.1 |
|07 A 4–6: asset identity, approvals and receiver acceptance limits |7.2 §1–4;Exercise 7.2 |
|07 A 7–10: proxy/failure/asset support/wrapper assumptions |7.3 §1–5;7.1 §4 |
|07 B1: two spenders/recipients, replacement and rejection |7.1 §1–5;6.2 ordering;Exercise 7.1 |
|07 B2: selective receiver, safe callbacks and rollback with pinned implementation |7.2 §1–5;7.1 §3;Exercise 7.2 design |
|07 B3: success/false/revert double and crediting caller, rollback and support policy |7.3 §1–5, complete ReturnBoundaryDemo in §3;7.1 §4;Module 05 |
|07 C1–2: asset identity/units and NFT custody versus fungible quantities |7.1 §1/5;7.2 §1–4 |

## Executed example validation

All Markdown Solidity demonstrations were extracted into a fresh temporary project, not into the repository's learner exercise directories. Environment: Forge 1.10.1, Solidity 0.8.30, Cancun target. Dependencies were installed from the exact versions shown: forge-std 1.9.7 (`77041d2ce690e692d6e03cc812b57d1ddaa4d505`) and OpenZeppelin Contracts 5.4.0 (`c64a1edb67b6e3f4a15cca8909c9482ad33a02b0`). No Anvil/public network was needed for these in-process tests.

Validated the initialization command and corrected an actual defect: `forge init --empty` still installs a default forge-std. Adding `--no-deps` lets the subsequent pinned install succeed instead of failing because the directory exists. This correction is in 5.1 and was communicated across the course.

Final combined run compiled 59 files and passed 12 tests across 10 suites, with zero failed/skipped tests:

- LimitBox: authorized update, exact outsider rejection with unchanged state, fresh-state independence.
- DispatchDemo: recipient NoThanks translated to DeliveryFailed; outer delivered/assets rolled back.
- StepCounter:256 fuzz cases; independent expected sum.
- StepCounterInvariant:64 runs ×32 depth,2048 calls, zero reverts;991 add and 1057 subtract calls in the recorded final run. Random action counts may vary.
- RefundDemo: bounded callback reproduces 12-wei payment for a 6-wei claim; trace captured.
- RelayDemo: controlled sender/origin demonstrates origin gate accepting forwarded action and caller gate rejecting it; no student TimedRecord implementation generated.
- DemoCoin: distinct owner/spender/recipient, allowance consumption and integer balances.
- DemoCollectible: accepting hook and exact rejecting hook with ownership rollback; trace captured.
- FeeReceiptDemo: true return and 190 delivered from requested 200 coexist.
- ReturnBoundaryDemo: false return converted to SafeERC20 failure, token custom revert propagated, and standard successful transfer remains usable.

A test-only mutation removed LimitBox's caller check. The exact-rejection test failed with “next call did not revert as expected,” demonstrating that it detects that specific authorization regression; the source was restored. Focused `-vvvv` traces were also captured for translated payout failure, duplicate refund callback and safe-NFT rollback. Temporary validation source/logs are not learner-facing solutions and are not committed.

## Source and structural checks

Primary references were inspected on 2026-11-27: official Forge testing/invariant/debugging documentation; versioned Solidity 0.8.30 error/security references; ERC-20/721 standards; OpenZeppelin ERC-20/721/proxy documentation and the pinned SafeERC20 source; Ethereum's MEV explanation. Stable standard/implementation facts are distinguished from deployment/market claims. No future protocol proposal is required by these exercises.

Local Markdown links, balanced code fences, source/demo references and no-whitespace-error checks were run for the owned files. The report itself must be added to the repository's exact public allowlist by the integration owner. Demonstration and exercise amounts/interfaces are deliberately different where implementation independence matters.

## Limits

Author-run builds/tests do not establish instructional usability or production security. No independent learner trial, Windows/WSL run, real token/contract audit or live MEV experiment was performed. The library installs need network access on first setup; later reproduction requires the pinned dependencies/compilers cached or packaged through the publication workflow. Proxy/oracle deployment, cryptographic protocols, advanced builder economics and production audit tooling remain explicitly bounded/deferred topics rather than hidden prerequisites.
