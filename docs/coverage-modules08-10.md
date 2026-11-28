# Modules 08–10: implemented coverage and validation

Implemented against PROMPT.md on 2026-11-27. This report maps the actual rewritten lessons, exercises and assessments and records checks performed. It is not a new implementation plan. Student submissions and personal exercise files were neither read as authoritative solutions nor modified.

## Shared instructional boundaries

The nine rewritten lessons introduce concepts before specialized operations, use worked examples distinct from independent tasks, interpret outputs and evidence limits, and include operational/security failure reasoning. Each module retains three separate exercise specifications and a 100-point assessment using the established 30/50/20 split. Arbitrary time estimates are removed. Modules08–09 use complete textbook Counter/SignalFeed demonstrations, not unspecified student implementations. Capstone source code and completed exercise answers are not supplied.

The exact upstream teaching producer is `SignalFeed.publish(uint256,uint256)` emitting `Sampled(uint256 indexed sensor,address indexed sender,uint256 measurement)`. Independent ReadingFeed exercises use the explicitly assigned `report`/ReadingSet schema. The two signatures are not mixed. ReadingFeed synthetic fixtures are provenance-labeled; real nonempty log demonstrations use the reconstructible textbook producer. Counter uses `increment()`/`value()` and constructor initialization from Module03.

## Module 08 exercise coverage

| Required operation/objective | Taught prerequisite | Evidence/independence |
|---|---|---|
| 8.1 A same signature/two emitters and scrambled order | §8.1.2 source binding; §8.1.5 ordering | Prediction uses own scenario |
| 8.1 B construct synthetic JSON with four records, IDs/addresses/positions/hashes | Modules02/04 ABI/JSON; §8.1.1 dictionaries/serialization; §8.1.2–4 schema | Synthetic construction explicitly allowed; no unspecified fixture download |
| 8.1 B separate loader, decoder and sorter | §8.1 pipeline and §8.1.1/4/5/6 | Analogous worked network/word examples, not full indexer |
| 8.1 B emitter/topic filtering, exact widths/address padding/malformed rejection | §8.1.2–4/6 | Students choose fixture values/test cases |
| 8.1 B read-only getLogs and empty-result interpretation | §8.1.1/3; Module02 request construction | Empty fresh-node query sufficient; optional complete SignalFeed path available |
| 8.1 C unavailable versus empty evidence, limits of valid decoding | §8.1.1/4/5 | Reasoning requirement taught before test |
| 8.1 submission/provenance/raw outputs | §8.1.5 and exercise instructions | Separates synthetic from observed inclusion |
| 8.2 A events/progress crash and duplicate effects | §8.2.1/4/5 | Worked credit/failure traces |
| 8.2 B SQL schema, unique identity, projection, checkpoint and database binding | §8.2.1–2; preceding exercise | Complete isolated inventory example teaches SQL, not chain-journal solution |
| 8.2 B duplicate import unchanged and conflicting payload rejection | §8.2.4 | Rowcount and payload comparison method taught |
| 8.2 B >signed64 amount and canonical decimal TEXT/Python int | §8.2.3 | Worked exact large-number output |
| 8.2 B rebuild latest view/numeric order/manual expected table | §8.2.6; §8.1.5 | Independent fixture/table, no copied expected output |
| 8.2 B empty range, injected exception, reopen/rollback, retry | §8.2.5; explicit executable rollback continuation | Exception placement and connection lifecycle taught |
| 8.2 C empty versus timeout; SQL SUM limitation | §8.2.3/5 | No outside SQL prerequisite assumed |
| 8.3 A shorter head versus no matching logs | §8.3.1 | Distinguishes availability/history/result semantics |
| 8.3 B extend prior journal and adapt schema to textbook SignalFeed | §8.1.2–4 and exercise starting-state instruction | Earlier learner artifact is explicitly named; source demo reconstructible |
| 8.3 B deploy/snapshot/report/index/revert/different report | Module03/04; §8.3.3 | Exact commands and restore success/failure interpretation provided |
| 8.3 B detect/rebuild under retained identity, manual oracle | §8.3.1–2/4–5 | No nonexistent persistent feed getter required |
| 8.3 B empty-range hash and full-reset refusal | §8.3.1/4/6 | Two experiments kept distinct |
| 8.3 C chainID limits, redeploy versus recovery, Anvil versus finality | §8.3.4/6; Modules00–01 | No protocol consensus implementation required |

## Module 09 exercise coverage

| Required operation/objective | Taught prerequisite | Evidence/independence |
|---|---|---|
| 9.1 A shared IDs/accounts/code/initialization ambiguity | §9.1.1–2 | Explicit identity distinctions |
| 9.1 B manifest structure and build/creation/runtime capture | §9.1.2–3 | Illustrative schema is not completed manifest |
| 9.1 B Python guard, Cast hashing via subprocess, tri-state errors | §9.1.4 plus Module08 RPC/file handling | Narrow code examples, independently composed verifier |
| 9.1 B second node/wrongID/reset/altered expectation | §9.1.5 | Explicit node command/ports/start conditions |
| 9.1 B no-write evidence and no self-overwriting expectations | §9.1.4–5 | Source/request audit plus nonce/block support |
| 9.1 C verify before signing and provider trust | §9.1.6 | Identity separated from authority |
| 9.2 A source receipt versus destination completion | §9.2.4–5 | Bridge state model taught first |
| 9.2 B synthetic timeline, source-noncanonical branch | §9.2.5 | Worked different heights, student reasons from supplied scenario |
| 9.2 C execution order/gas/block versus consensus slot/proposer/finality | §9.2.1/3; Module01 §1.3.10/captured case | Actual read-only case or explicitly labeled captured/schema fallback |
| 9.2 C local pool/builder/relay provenance limits | §9.2.1–3 | Does not infer relay from fee recipient |
| 9.2 C bounded Beacon schema and proposal status lookup | §9.2.2–3 | Named fields/endpoints and primary references; no node infrastructure |
| 9.2 submission/current-status limitations | §9.2.3; Module00 source method | Access failures labeled, no invented live values |
| 9.3 A matching deposit attribution | §9.3.1/3 | Nonce/state not overclaimed |
| 9.3 B deploy/guard/fixed-state/simulate/send/capture/reconcile | §9.3.2; §9.1.3–5 | Worked Counter with explicit source reconstruction |
| 9.3 B missing-response experiment and no resending | §9.3.2–3 | Honest simulated response loss, real read-only reconciliation |
| 9.3 B wrong address/reset guard and safe read retry | §9.1.5; §9.3.3/5 | Distinguishes transaction and business identity |
| 9.3 B monitor/decision table and design-versus-observation labels | §9.3.4–5 | Defined condition/evidence/impact/next-read method |
| 9.3 C local recovery versus chain writes | §9.3.1/3/5 | Mutation boundaries explicit |

## Module 10 exercise coverage

| Required operation/objective | Taught prerequisite | Evidence/independence |
|---|---|---|
| 10.1 A release/rejecting payout trace | §10.1.1–3; Module06 rollback/accounting | Different amount from textbook arithmetic |
| 10.1 B empty project/pins/storage/state/ID/getters | §10.1.1/5; Modules03/05 | Architecture guidance without finished contract |
| 10.1 B roles/boundaries/errors/rejections | §10.1.1/5; Modules04/05/06 | Exact preconditions and test categories supplied |
| 10.1 B owner totals/solvency/failed payout/callbacks | §10.1.2–3; Module06 | Honest separate assets make loss observable |
| 10.1 B event schema/causal order/revert | §10.1.4; Module04 | Exact indexed schema retained |
| 10.1 C callback-visible effects/ownership ambiguity | §10.1.2–4 | Independent security explanation |
| 10.2 A duplicate Withdrawn effect | §10.2.3–4; §8.2.4 | Dedupe must include effects |
| 10.2 B explicit inputs/manifest/provider ranges | §10.2.1; Modules08/09 | No automatic chain writes/redeployment |
| 10.2 B four exact decoder schemas/Keccak/raw identity | §10.2.2; §10.1.4; Module08 | Student builds decoder, no complete solution file |
| 10.2 B valid transitions/lossless storage/atomic prefix | §10.2.3–4; Module08 | Semantics/representation both covered |
| 10.2 B all required malformed/duplicate/empty/large/failure tests | §10.2.4 integration-testing progression | Own synthetic or captured fixtures explicitly supported |
| 10.2 B retained-suffix recovery/full reset/CLI/pinned getters | §10.2.5; Modules08/09 | Scope/getter ABI documented by student first |
| 10.2 C stop/retry/rebuild/stale identity decisions | §10.2.1/4/5; §8.3.6 | Error classes distinguished |
| 10.3 A decode/order/history/projector/getter diagnostic | §10.2.2–5; §10.3.1–2 | Smallest-evidence method taught |
| 10.3 B own expected table/clean project/handoff | §10.3.1–2/5 | Different values, no copied exercise outcome |
| 10.3 B named security cases/bounded fuzz/action coverage | §10.3.3; Modules05/06 | Tests must admit useful successful actions |
| 10.3 B unsolicited balance versus liabilities | §10.3.3 | Explicit anvil_setBalance/vm.deal semantics |
| 10.3 B duplicate/replay/pinned reconciliation/suffix/reset | §10.3.2/4; §10.2.4–5 | Separate observed cases and unchanged identity |
| 10.3 C reproducible first-failure report and residual limits | §10.3.5–6 | No production audit/key-custody claim |

## Assessment coverage

All assessments preserve ten 3-point knowledge questions, practical assignments weighted10/15/25 and two10-point design answers. Practical rubric remains60% required behavior/30% reproducible evidence/10% clarity; design remains6 model/4 application. The revised practical text names explicit source/fixture starting states and prerequisite lessons.

| Module/objective | Instruction |
|---|---|
| 08 A1–3 source/filter/numeric order/chunks | §8.1.2–5 |
| 08 A4–6 uniqueness/lossless integer/atomic checkpoint | §8.2.1–5 |
| 08 A7–10 checkpoint hashes/orphan repair/reset/empty ranges | §8.3.1–6 |
| 08 B1 independent packet/decoder10 | Lesson8.1 + Exercise8.1 |
| 08 B2 atomic two-range lossless replay15 | Lesson8.2 + Exercise8.2 |
| 08 B3 common prefix/competing suffix/duplicate/live recovery25 | Lesson8.3 + Exercise8.3 |
| 08 C source/decode/project separation and raw evidence20 | §8.1.1/5, §8.2.6, §8.3.1–5 |
| 09 A1–3 chainID/creation/runtime identity | §9.1.1–4 |
| 09 A4–6 consensus proposer/relay trust/L2 fees | §9.2.1–4 |
| 09 A7–10 inclusion/retry/guard/no-hash reconciliation | §9.3.1–3, §9.1.6 |
| 09 B1 two manifests/negative read-only guard10 | Lesson9.1 + Exercise9.1 |
| 09 B2 two-chain evidence and actual/schema production investigation15 | Lesson9.2 + Exercise9.2; Module01 captured case |
| 09 B3 clean operation/recovery/monitoring25 | Lesson9.3 + Exercise9.3 |
| 09 C deployment ambiguity and network-specific operation20 | §9.1.1–6; §9.2.1–6; §9.3.4 |
| 10 A1–3 roles/deadline/recipient | §10.1.1–3 |
| 10 A4–6 identity/duplicates/pinned comparison | §10.2.1/4/5 |
| 10 A7–10 payout rollback/owner assertions/surplus/cleanroom | §10.1.2–3; §10.3.1–3 |
| 10 B1 contract10 | Lesson10.1 checkpointsA–D; Modules03–07 |
| 10 B2 indexer15 | Lesson10.2 checkpointsE–I; Modules08–09 |
| 10 B3 complete demonstration25 | Lesson10.3 checkpointsJ–M; Exercises10.1–3 |
| 10 C isolation and commit-boundary limits20 | §10.1.2–4; §10.2.3–5; §10.3.3–4 |

## Actual executable checks

Environment: Foundry1.10.1, solc0.8.30, Cancun EVM target, fresh Anvil on loopback22545 with `--hardfork cancun`, Python3.15.2. All generated projects/databases/scripts lived in a temporary directory and the node was terminated. No student exercise file or capstone solution was created in the repository.

- Extracted exact Counter and SignalFeed Solidity teaching fences from Modules03/04; compiled both successfully with the pinned compiler/target, then deployed on disposable Anvil.
- Ran Lesson8.1's Python urllib/json chainID example with only the endpoint changed to isolated port: output31337. The exact word decoder printed `32 42`.
- Ran Lesson8.2's complete inventory SQL example, duplicate insertion continuation and explicit rollback continuation together. Exact total `100000000000000000007`; duplicate rowcount0; injected exception yielded `batch rolled back`, absent new row0 and unchanged progress2.
- Queried actual Sampled logs from a SignalFeed publish, verified topic count, sensor, sender padding and measurement. Took a postdeployment snapshot, published measurement11, restored successfully and published23. The inclusion hash changed; the new canonical query contained only23 and the original deployment receipt remained.
- Captured Counter creation receipt/current creation block/code, computed actual Keccak runtime hash, executed the manifest-parsing snippet and pinned initialization getter20.
- Simulated Counter increment and confirmed storage stayed20, then sent exactly one real local increment and confirmed successful receipt/pinned value21. This validates the operational demonstration without claiming an actual network timeout occurred.
- Applied `anvil_setBalance` to the analogous Counter fixture, verified total assets became256wei while stored counter remained21. This validates control semantics, not a completed escrow implementation.
- Restarted the entire disposable node and verified creation receipt absent and runtime code empty, supporting the separate stale-deployment guard case.

No complete Lab Escrow implementation is supplied or author-run as a student answer. Its integration requirements are checked against preceding mechanisms and the explicit transition/event/accounting model. A learner or reviewer still must implement and test the capstone independently; passing isolated examples does not establish the correctness of that future implementation.

A final local-link/code-fence/owned-file whitespace check passed. External HTTP checking reached19 distinct URLs; several official Ethereum/Solidity pages returned403 to the automated urllib client while the browser/search tool could read the primary references. These are recorded as access restrictions, not falsely reported as missing source documents. Lesson fallbacks distinguish source/schema evidence from fresh observation.

## Sources and limits

Primary references consulted during implementation: Python sqlite3/json/urllib documentation, execution JSON-RPC/API specification, Ethereum node architecture/MEV/scaling documentation, Beacon API specification, EIP7732 and Glamsterdam status page. Time-sensitive production/proposal distinctions are dated2026-11-27 and cross-reference the course source register. Mainnet observations reuse Module01's actual captured case, keeping execution/consensus fields and old-receipt retention limits distinct.

Checks establish the described commands/examples on one tool/OS version, not every future provider/client or Windows configuration. Source access can fail; schema/captured evidence is labeled rather than invented live output. Independent learner usability review and production security/validator/key-custody certification are outside these checks. Advanced token/bridge/upgrade/MEV research remains outside the local capstone's implementation scope.
