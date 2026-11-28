# Course-wide prerequisite coverage and validation

Implementation date: 2026-11-27, America/Chicago. This report supersedes the earlier pilot-stage coverage for the comprehensive rewrite. The implementation follows `PROMPT.md`: all 27 textbook chapters, 27 independent exercise specifications, nine assessments and nine indexes in Modules 02–10 are revised. Modules 00–01 retain their instructional baseline and add block-production mechanisms, controlled pool/mining/nonce experiments and real mainnet evidence. There are 34 canonical lessons and independent exercises across Modules 00–10.

## Instructional standard and dependency review

The course teaches mechanisms and vocabulary before required operations. Worked demonstrations use different application names/amounts from independent tasks and include source/context, commands, output interpretation and evidence limits. Exercises retain prediction, implementation, security reasoning and reproducible observations. No arbitrary chapter length/time limits, learner solutions, completed capstone source or answer keys are added.

Follow the actual progression: orientation → accounts/transactions/blocks → RPC/ABI → Solidity/deployment/types/callers → interfaces/callbacks/state machines → tests/traces/fuzz/invariants → threat/authority/accounting/order reasoning → token/dependency integration → Python log/journal/projection/recovery → deployment/network/operations → capstone integration. The post-foundation roadmap stays separate. Framework, library and schema concepts are not assumed merely because the learner recognizes Ethereum terminology.

Cross-module artifact contracts were checked explicitly:

| Artifact / convention | Introduced and consumed |
|---|---|
| `Counter`, compiler 0.8.30, Cancun target/node baseline | 3.1 source/build/deploy; reused as a recreated textbook demonstration in 9.1/9.3, never as an assumed private exercise file |
| `RecordDemo`, storage/memory/calldata distinctions | 3.2 complete teaching example; independent record implementations remain student work |
| `SignalFeed.publish` / `Sampled(uint256,address,uint256)` | 4.1 worked event source and live 8.1 investigation |
| `ReadingFeed.report` / `ReadingSet(uint256 indexed id,address indexed writer,uint256 value)` | 4.1 independent task; 8.1 can construct a clearly synthetic packet instead of requiring a nonexistent completed implementation |
| `TimedRecord.open/release/refund/lookup` and Missing/Active/Released/Refunded | Explicit 4.3 exercise API; 5/6 tests restate or reference this API rather than inventing later function names |
| Local credits, rejection, recipient control and rollback | 4.2 teaching mechanisms; independent fixtures and precise 5.2/5.3 test interfaces; 6.3 transfers reasoning to active/unpaid accounting |
| Forge/forge-std, Test/vm, independent models/targets | Full pinned setup in 5.1; trace/fuzz/handler progression in 5.2/5.3; applied in security/token/capstone work |
| ERC-20/721 and pinned OpenZeppelin behavior | 7.1–7.3; simplified exercise ledgers explicitly distinguish omitted compliance behavior from library demonstrations |
| Python HTTP/JSON/files, source/decoder/journal/projector/checkpoint | 8.1–8.3; explicit stdlib/SQL demonstration and transaction semantics; reused in 9.1 identity guards and10.2 integration |
| Manifest and network/creation/code identity | Deployment evidence starts in 3.1, complete guard in9.1, mandatory before10.2 ingestion/recovery |
| Lab Escrow API/events/owner credits and recovery boundary | Stable10.1 specification; checkpoints across10.1–10.3 link to earlier mechanisms without giving the complete implementation |

Students create new isolated projects/copies as specified. They must not overwrite earlier submissions. Repository checks and publication inputs use the public manifest/allowlist rather than sweeping ignored directories.

## Exercise prerequisite audit — Modules 00–01 additions

The unchanged introductory/account/transfer prerequisites are mapped in the [earlier Modules 00–01 report](modules00-01-validation.md). Its old practical counts and assessment wording describe the first pilot, not the new block-formation tasks. Current additions/replacements are mapped here:

| Required operation / reasoning | Teaching prerequisite and scope |
|---|---|
| Exercise0.1 D: pool/proposer/builder/relay paths, validation versus infrastructure | 0.1 §7 defines roles, local-pool limits, external PBS and ordering/delivery analysis; §4 supplies boundary method |
| Orientation assessment A: ordering/delivery roles within the 25-point architecture task | 0.1 §7; Exercise0.1 D; the total assessment remains100 |
| 1.3 A/B: changed hash, auto-mined receipt/parent/membership and reset | 1.3 §1–7; same fixed-state and missing-evidence methods as pilot |
| 1.3 C: explicit manual node setup, new recipient, nonces, value/tip/cap terms | 1.3 §8–9; 1.2 §1–4/6; explicit fresh-node options and integer units shown |
| 1.3 C: pending status/content/transaction, absent receipt, latest/pending nonce | 1.3 §9 complete before-mining command sequence and observed result interpretation |
| 1.3 C: explicit mine, header/list/indexes and per/cumulative/block gas | 1.3 §9 complete mined-block commands,63000-gas worked comparison and cumulative-accounting explanation |
| 1.3 C: FIFO versus fees with unchanged input terms | 1.3 §9 verified two-run policy example; same-sender eligibility distinguished from cross-sender order |
| 1.3 C: nonce1 gap, empty block, nonce0 repair | 1.3 §9 separate fresh-gap demonstration; arrival order cannot waive nonce validity |
| 1.3 C: commutative plain transfers versus competing contract operations | 1.3 §8 reservation scenario and §9 policy limits; no unexplained Solidity required |
| 1.3 D: another beacon slot, payload execution identity and block-by-hash lookup | 1.3 §10 complete beacon/execution reader; exact bounded `eth_getBlockByHash` reference/parameters assigned in exercise |
| 1.3 D: proposer index, beacon root/canonical flag, execution resource/fee/order fields | 1.3 §10 Python key access/hex decoding and interface comparison table; provider/retention limitations explicit |
| 1.3 D: source failure/offline recorded analysis | 1.3 §10 and committed reference subset with actual retrieval/source metadata; no invented live observation |
| 1.3 E/submission: labels, consensus evidence and simulator limits | 1.3 §2/5/8–10; old A/B/C exercise naming updated to separate manual/mainnet evidence from automining/reset |

## Exercise and assessment maps — Modules 02–10

Detailed requirement-to-instruction tables, every module's knowledge/practical/design assessment objectives, and actual demonstration checks are recorded in the three owned reports:

- [Modules02–04](coverage-modules02-04.md): raw RPC, quantities/bytes/errors, pinned requests/simulation/ABI; compiler/creation/runtime/storage/callers; events, payable/fallback/recipient callbacks and timed state machines.
- [Modules05–07](coverage-modules05-07.md): pinned Forge setup, isolation/actors/precise failures/traces, meaningful fuzz/handler domains, reentrancy/authority/accounting/ordering, ERC standards/libraries/callbacks/dependencies.
- [Modules08–10](coverage-modules08-10.md): stdlib transport/decoding, SQL/idempotency/lossless amounts/atomic batches, suffix recovery and reset; manifests, clients/builders/L2/operations; capstone implementation checkpoints and evidence.

Each report maps exercise prediction/investigation/design/submission requirements to explicit taught sections or bounded primary sources. A file created by an independent exercise is never silently treated as provided course infrastructure; instructions state how to recreate a teaching demo or construct a labeled synthetic packet when appropriate. The capstone retains independent source/tests/indexer creation.

## Assessment alignment

Modules02–10 preserve100 points: knowledge30, practical10+15+25, design20, with original practical requirements/evidence/clarity and design model/application weightings made explicit. Unsupported or premature questions were replaced with taught objectives; exact changes are identified in the owned reports. No student answer key is published.

Module01 also preserves100: A30, B1 snapshot10, B2 transfer reconciliation15, B3 formation/history/production-evidence25, C20. Revised A7/A9 add formation/nonce/role and execution-versus-consensus field distinctions. B3's25 points are8 linked-history/reset,10 manual pool/order/gap/resource evidence,7 real-block evidence/limits. Every requirement maps to1.3 §3–10 and the revised exercise. C still tests balance-versus-obligation and uncertain submission/canonicality/settlement policy. Module00's architecture task reallocates its existing25 points to include proposer/builder/relay/ordering knowledge; its remaining20/30/25 components remain intact.

## Executable block-production and mainnet checks

Root validation used Foundry1.10.1, an isolated loopback Anvil on19545, Cancun rules and temporary directories. Other validation ports are isolated per report. No existing learner node, private project, public write or production service was used.

Executed the literal new Markdown Bash blocks for pending submission and manual mining under both `--order fifo` and `--order fees`. Independently queried JSON-RPC and checked:

- No auto-produced block before mining; three admitted requests, no receipt, latest Alice nonce0 and pending view2.
- FIFO order A0,A1,B0; fee-policy order B0,A0,A1 for the documented inputs. Alice1's higher tip did not overtake Alice0.
- Three individual21000-gas receipts, block63000 and cumulative totals21000/42000/63000; identities/indexes matched.
- Isolated nonce1 classified queued, explicit empty block while nonce0 was absent, then nonce0 before nonce1 once the prerequisite arrived.
- Anvil controls do not claim proposer/validator coordination, a relay market, censorship measurements or consensus finality.

Executed the literal read-only `curl`/Cast/Python mainnet reader and compared consensus/execution evidence. Slot4700013 reported proposer347963 and payload execution number15537394; both interfaces reported execution hash `0x56a9bb0302da44b8c0b3df540781424684c3af04d0b7a38d72842b762076a664`. The block contained80 transactions and used29983006 of30000000 gas at base fee48811794595 wei/gas. Beacon/header responses reported canonical/finalized true and execution optimistic false. These are provider assertions, not a locally verified consensus proof.

The provider returned null for the first three historical receipt queries while serving the block. The committed subset preserves that limit and source/retrieval metadata. A second assigned slot4700014 was checked for availability and maps to execution15537395; no completed independent exercise artifact is committed. Alternative public providers returned access/DNS failures in this environment, reinforcing the explicit offline/uncertainty policy rather than justifying fabricated receipts.

## Integration, repository and publication checks

`course.json` supplies34 stable lesson/exercise identities and the canonical module indexes/assessments. `scripts/check_course.py` checks module counts/order, real paths, local heading links, language-tagged fences, unsafe active HTML/links and accidentally tracked student/private artifacts. It deliberately ignores literal code when parsing Markdown links; Solidity array-construction syntax is not a link. The GitHub Actions workflow runs offline integrity and committed-whitespace checks with read-only repository permissions.

Primary sources and commands are inspected/dated in lessons and reports. Final offline integrity validation passed for11 modules,34 lesson/exercise pairs,106 public Markdown files and348 local links. Public-link probing checked108 distinct URLs; an obsolete Foundry create-reference URL was corrected, and the final probe had one transient503 on the prior Python-course setup link (a separate retry returned200, so all108 resolved across the check/retry). CI state is recorded in the integrated PR, with inaccessible sources treated separately from broken local structure. Independent read-only integration review found and corrected a missing8.1 test-prerequisite pointer and hardened canonical-path checks: manifest inputs and local file links must be repository-contained public sources. Regression tests reject an existing ignored learner file, absolute/traversal paths and a symlink escape; both test methods passed. The mainnet reader now uses a unique temporary directory to avoid overwriting prior investigation evidence. There is no pedagogical chapter-length threshold.

The new PUBLISH requirements now describe self-hosted Offband Learn; Cloudflare Pages is explicitly superseded. [Publishing readiness](publishing-readiness.md) documents canonical inputs, browser-local answers/export/import, sanitized static rendering, generated downloads and observed hosting boundaries. No platform application, production route/DNS/firewall/certificate change or remote execution service is included in this rewrite.

## Remaining limitations and advanced scope

Author-run demonstrations and mutation/negative tests support specific behavior; they are not an independent learner trial or a production security audit. Tests cover the recorded tool/OS environment, not every Foundry release or Linux/WSL combination. External source availability and mainnet provider retention can change. Pinned specs and recorded-source alternatives preserve honest independent study; network-dependent installs still require access or cached dependencies.

Advanced consensus algorithms, cryptographic implementations, builder economics, production validator operation, bridge implementations and full smart-account engineering remain explicit post-foundation routes, not hidden core prerequisites. Lab Escrow stays native-ETH, single-chain, no administrator/upgrades/oracles/tokens, with a standard-library SQLite indexer. A course-wide redistribution license remains an owner decision before public release packaging. Publishing and infrastructure work remain separate from this curriculum PR.
