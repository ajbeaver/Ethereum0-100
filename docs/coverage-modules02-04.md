# Modules 02–04 — Instruction coverage and validation

Implementation and primary-source review: 2026-11-27. This report covers the rewritten nine textbook lessons, nine independent exercises, three module indexes and three 100-point assessments. It records what was taught and checked, not a proposed outline or a student answer key.

## Module 02 exercise coverage

| Required exercise operation/objective | Instruction before the task |
|---|---|
| 2.1 A: connection failure versus RPC error versus null result | 2.1 §1/5 demonstrates layers, envelopes and interpretation |
| 2.1 B: construct raw chain ID, head and pinned balance requests | 2.1 §1/3 complete Curl request/response and method signature |
| 2.1 B: account variable/JSON quoting and block argument provenance | 2.1 §3 complete placeholder and variable forms; no address-derived metadata assumption |
| 2.1 B: decode quantities, retain hash, compare invented method | 2.1 §2 integer example, §4 block lookup, §5 error demonstration |
| 2.1 C: unavailable versus included-failed receipt handling | 2.1 §5/6 and Module 01 uncertainty/reconciliation |
| 2.1 evidence: predictions, raw transcript, calculations/context/discrepancies | Exercise submission rules and 2.1 §1–6 observation limits |
| 2.2 A: simulation return/balance/nonce/block prediction | 2.2 §1–2 discarded-effects model and worked local comparison |
| 2.2 B: construct changed-value eth_call and estimate | 2.2 §2/4 complete request/estimation syntax |
| 2.2 B: compare broadcast, fixed state, receipt and sender fees | 2.2 §2, Module 01 balance equations; §3 context preservation |
| 2.2 C: state/context/order changes after preflight | 2.2 §3/5 explicit ordering and evidence-stage examples |
| 2.2 evidence: distinguish observed from interpreted results | 2.2 §1/5 and exercise artifact requirements |
| 2.3 A: one integer encoding, 255→256 byte change | 2.3 §1–2 selector/static word example |
| 2.3 B: address/integer, address/string encoding and independent decode | 2.3 §2 address-word rules; §3 mixed-head/tail example; §4 inspection procedure |
| 2.3 B: offsets, length, padding, byte counts and target separation | 2.3 §2–4 explicitly distinguishes selector, tuple and transaction destination |
| 2.3 C: target/schema/selector security limits | 2.3 §5–6 interface trust and versioned specification method |
| 2.3 evidence: annotated payload versus pasted encoder output | 2.3 §4 and exercise completion criteria |

## Module 03 exercise coverage

| Required exercise operation/objective | Instruction before the task |
|---|---|
| 3.1 A: two instances and runtime/state comparison | 3.1 §1/3/5–6 explains storage-initialized instances and immutable exception |
| 3.1 B: create independent Meter project/config/source | 3.1 §2 project layout and complete Counter; §3 syntax and arithmetic |
| 3.1 B: constructor/getter/parameterized update, two deployments | 3.1 §3/5 constructor and method mechanics; Module 02 typed arguments |
| 3.1 B/C: source/build/runtime/deployment/receipt identity | 3.1 §1/4–6 command interpretation and evidence checklist |
| 3.1 evidence: preserve coursework and separate demo | 3.1 §2 and exercise new-directory requirement |
| 3.2 A: missing record and memory/storage simulation versus send | 3.2 §1–4 complete RecordDemo and explicit expected observations |
| 3.2 B: mapping-to-struct, Boolean existence, write/read/preview | 3.2 §1–3 types/defaults, assignment and view/data locations |
| 3.2 B: missing/zero/two IDs/replacement/persisted-state proof | 3.2 §2/4 complete getters and distinct record observations; write replacement is an independent policy variation |
| 3.2 C: zero/default/terminal schema ambiguity | 3.2 §1/2/5 explicit existence and retained-history reasoning |
| 3.2 evidence: document chosen ABI/config and actual getters | 3.1 deployment workflow, 3.2 §4 and exercise submission instructions |
| 3.3 A: direct/relay immediate caller, nonpayable positive value | 3.3 §1–2 frame/context/permission and payable semantics |
| 3.3 B: immutable operator, overwrite/check/custom error | 3.3 §2 complete GateDemo, §3 simulation/error/committed observation |
| 3.3 B: observe separate ForwarderDemo rejection | 3.3 §2/4 complete interface/forwarder and deployment/call commands |
| 3.3 C: factory ownership and test plan | 3.3 §4 explains creation frame, explicit operator input and conceptual new syntax; test implementation deferred to Module 05 |
| 3.3 evidence: unauthorized simulation versus mined failure | 3.3 §3/5 error selector, rollback and stage distinction |

## Module 04 exercise coverage

| Required exercise operation/objective | Instruction before the task |
|---|---|
| 4.1 A: ReadingSet topics/data/reverted-log prediction | 4.1 §1/3/5 event layout and included rollback demonstration |
| 4.1 B: implement ReadingFeed with specified report/schema | 4.1 §2 complete analogous SignalFeed and §6 exact independent interface/schema |
| 4.1 B: two writers, receipts, bounded raw logs | 4.1 §2/4 full deployment/send/query sequence; caller selection from Module 03 |
| 4.1 B: emitter/topic/ID/writer/value decode, padding and ID filter | 4.1 §3 typed-region table and §4 topic-word/filter instructions |
| 4.1 C: emitter versus signature, state promise and canonicality | 4.1 §5–6 interface/evidence boundaries and Module 01 block identity |
| 4.1 evidence: producer declaration, actual receipt/query/context | Exercise instructions; later indexing does not silently require learner files |
| 4.2 A: low-level failure versus outer revert/callback | 4.2 §1/2/4 dispatch, call frame, Boolean result and rollback |
| 4.2 B: per-caller positive deposits, full-credit payout, getter | Module 03 mapping/storage/checks; 4.2 §2 complete single-claim analogy, generalized independently to per-user credits |
| 4.2 B: reject fixture and ordinary/rejected/alternate payout | 4.2 §2 complete receive/reject fixtures, §3–4 deployment/inspection/recovery |
| 4.2 B: two-user isolation and gas-aware evidence | 4.2 §5 failure isolation/obligations; Module 01 actual fees |
| 4.2 C: pull versus batch push, remaining callback risk | 4.2 §1–2/5; Module 06 further security work explicitly required |
| 4.2 evidence: source/config, status/stage, getters/receipts | 4.2 §3–4 and exercise submission rules |
| 4.3 A: active/outsider/terminal deadline cases | 4.3 §1–2 guard separation and time partition |
| 4.3 B: nonpayable multi-record policy, explicit API and IDs | Module 03 mappings/roles; 4.3 §1/3/6 analogy and independent interface requirements |
| 4.3 B: events, terminal retention and unchanged rejections | 4.1 event workflow; 4.3 §1/3/6 pre/postconditions |
| 4.3 B: exact included equality, snapshots and separate branches | 4.3 §4–5 complete local timestamp/mining/restore commands and expected outputs |
| 4.3 C: overlapping predicates and order-dependent winner | 4.3 §2 distinguishes overlapping time guards from sequential state-transition protection |
| 4.3 evidence: initial state per case, actual execution timestamp | 4.3 §4–6 explicitly prohibits mislabeled terminal/time comparisons |

## Assessment coverage and retained scoring

Each module retains 30 knowledge, 50 independent practice (10/15/25), and 20 design points. Knowledge requires justified choice (1 option + 2 explanation); practice retains 60% behavior/30% evidence/10% clarity; each design response retains 6 mechanism + 4 application. Criteria now name the observable behaviors instead of relying solely on a generic rubric.

| Assessment objective | Prerequisite |
|---|---|
| 02 A1–3 envelope correlation/data/null/errors | 2.1 §1–5 |
| 02 A4–6 simulation persistence/context/nonce | 2.2 §1–4 |
| 02 A7–10 selector/static word/dynamic offset/target | 2.3 §1–5 |
| 02 B1 pinned before/after two-party raw reads and earlier-state requery | 2.1 §1–5 plus Module 01 transfer |
| 02 B2 two simulations/one real transfer, balances/nonces/estimate/fee | 2.2 §1–5 plus Module 01 reconciliation |
| 02 B3 address+integer and address+bytes layout/padding | 2.3 §1–4, including explicit bytes versus string/bytes32 rule |
| 02 C1 common observed state and provider limitations | 2.1 §4/6 |
| 02 C2 preflight versus receipt/application evidence | 2.2 §1/3/5 |
| 03 A1–3 creation/runtime/storage | 3.1 §1–5 |
| 03 A4–6 mapping defaults/storage references/no enumeration | 3.2 §1–4 |
| 03 A7–10 caller/value/rollback/payable | 3.3 §1–5 |
| 03 B1 StepCounter parameterized state/two instances/two increments | 3.1 §2–6, 3.2 §1 arithmetic |
| 03 B2 TicketBook states/IDs/zero/missing/terminal/two records | 3.2 §1–5; independent method choices documented |
| 03 B3 TipJar per-caller/aggregate positive contributions and zero rejection | 3.2 mapping/storage plus 3.3 §1–3/5 payable/error/failure |
| 03 C1 artifact versus instances | 3.1 §1/5–6 |
| 03 C2 enum zero/default schema | 3.2 §1–2/5 |
| 04 A1–3 signature/data/contract log limits | 4.1 §1–3 |
| 04 A4–6 payable/value/low-level false/forced surplus | 4.2 §1–5 |
| 04 A7–10 time partition/repeat rejection/timestamp/additional guards | 4.3 §1–3 |
| 04 B1 two event signatures, selected raw query and decode | 4.1 §1–4/6 |
| 04 B2 independent partial-credit variant/two users/overdraft | 4.2 §1–5 and explicitly taught partial-withdrawal input/accounting rule; Module 03 checked arithmetic/mappings |
| 04 B3 two-role nonpayable timed approval and distinct events | 4.3 §1–6, 3.3 explicit roles, 4.1 events |
| 04 C1 historical event actor/identity | 4.1 §2/6 |
| 04 C2 rejection isolation/pull versus push | 4.2 §4–5 |

## Disposable executable checks

Environment: Foundry Cast/Forge/Anvil 1.10.1, Solidity 0.8.30, Cancun target and explicit Cancun Anvil, Python 3.15.2. A temporary directory held extracted textbook source; a dedicated process bound to `127.0.0.1:20545` was terminated at completion. No student source, answer file or public network was changed. No demonstration source files were added outside Markdown.

Author validation extracted six full Solidity fences into six temporary source files and successfully compiled ten contracts and one interface. Deployed using the documented `forge create --unlocked --broadcast` path and checked observed outcomes independently with RPC/getters:

- Counter initializes at 7 and commits increment to 8.
- RecordDemo returns default missing values, simulates memory preview 15 without changing stored 10, commits storage bump to 12, and preserves amount with Closed state.
- GateDemo rejects Bob, admits Alice, accepts exactly five-wei paid progress, and rejects Alice's indirect call through ForwarderDemo because the immediate caller differs.
- SignalFeed produces the expected full signature topic, sensor word, writer word and measurement; bounded `eth_getLogs` returns it. An explicitly included `publishThenFail` status-0 execution leaves no log.
- DispatchDemo distinguishes empty receive from unknown-selector fallback. ReceiptDemo code runs during payout. RejectDemo causes status 0, restores the 13-wei claim/balance, and permits alternate-recipient recovery.
- WindowDemo commits finish before the deadline, restores Ready via snapshot, rejects finish at equality without automatically expiring, and commits expiry at exact equality with explicit gas. Receipt block timestamps and final phase were checked.
- Local ABI encoders produce the stated selector and 36/68/100/132-byte static/dynamic example sizes. `cast abi-encode` produces a 32-byte topic argument and `cast to-hex` preserves quantity semantics.
- Raw Curl chain-ID response and invented-method error are distinct; `eth_call` returns empty bytes and preserves balances; plain transfer estimation returned `0x5208` on this fixture.

## References, structure and remaining limits

Primary references were checked on 2026-11-27: Ethereum JSON-RPC and execution-apis, Solidity's versioned 0.8.30 ABI/contracts/types/security sections, and the Foundry/Anvil command references. Lessons teach how to locate schemas and bound lookups rather than silently requiring complete external manuals. Statements about local behavior are scoped to the pinned environment; code/interface support elsewhere must be checked.

All nine exercises now name their prerequisite sections and evidence artifacts; no required fixture must be discovered from an unspecified or nonexistent file. Existing local learner files were neither opened for solutions nor modified. Module 08's complete worked live producer is the textbook SignalFeed; ReadingFeed remains independent work with an explicitly documented schema. Modules 05–07 were notified of GatedMeter, LocalCredits and TimedRecord interfaces.

The checks validate executable mechanics, not independent learner comprehension or production security. No full student implementation or assessment answer was generated. Broader fuzzing/adversarial testing, generalized RPC retries, arbitrary ABI decoding and production wallet/validator operations remain later coursework or advanced study. A learner review should still test whether they can explain each result and identify its limits.
