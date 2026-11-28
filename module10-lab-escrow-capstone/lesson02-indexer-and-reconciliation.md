# Lesson 10.2 — Integrate the event journal, projection and verifier

**Module:** [10 — Lab Escrow Capstone](README.md)

**Prerequisites:** Lesson 10.1's stable contract/event/getter specification, Module 08's Python/SQLite pipeline and recovery, and Module 09's manifest checks. Your implementation is still independent; this chapter gives integration boundaries and acceptance checkpoints rather than a completed indexer.

## Objectives and architecture

Build a standard-library Python tool that validates deployment identity, imports canonical event evidence, projects obligations and compares them with pinned contract state. Keep functions for RPC retrieval, schema decoding, state transition, persistence and presentation separate so saved evidence can test each layer.

## 10.2.1 — Checkpoint E: define inputs and validation

`indexer.py` must accept explicit RPC URL, deployment manifest path and database path. You may choose command names such as inspect/import/rebuild/verify; document their read/write behavior. Local database mutation is different from broadcasting an Ethereum transaction. The indexer must not authorize chain writes or automatically redeploy a contract when identity fails.

Validate the manifest before accepting logs. Bind the database to the same deployment. Check chain ID, creation receipt/address/status, current creation block hash and observed runtime-code hash using Module 09's method. A full reset invalidates creation identity; a changed suffix under a retained deployment calls for a different recovery path. A network outage is unresolved evidence, not either identity outcome.

Capture a bounded end height/hash and scan inclusive chunks from creation. Filter by emitter and the four known topic-zero signatures. Empty successful ranges are valid checkpoint progress; RPC errors, malformed responses and unavailable historical evidence are not. A provider's capability limit should produce a clear diagnostic or documented smaller retry, not a false claim that the range contained no events.

## 10.2.2 — Checkpoint F: decode known schemas exactly

For each event in Lesson 10.1, write down the number and meaning of topics/data words before coding. Opened has topic zero plus three indexed arguments and two data words. Released/Refunded have topic zero plus two indexed arguments and one data word. Withdrawn has topic zero plus two indexed addresses and one amount word. Validate widths, address padding and nonnegative numeric positions before interpretation.

The same uint256 decoder can read an ID, amount or deadline, but the schema assigns meaning. Do not turn a payee topic into a payer field because their byte widths match. Keep source log identity and raw bytes next to decoded values for auditability. Normalize comparison case for addresses without truncating leading bytes.

Use `cast keccak` to calculate the four canonical topic hashes once and retain the expected values or invoke Cast through argument lists as taught in 9.1. Python's `hashlib.sha3_256` is a different function. A wrong topic hash can produce a successful empty result, which is why filter verification matters before concluding no deposits exist.

## 10.2.3 — Checkpoint G: replay obligations, not just event names

Apply accepted logs in numeric `(block number, transaction index, log index)` order. The projector's transition rules follow the contract model:

| Event | Required prior interpretation | New interpretation |
|---|---|---|
| Opened | ID absent; positive principal; valid parties/deadline under the event contract | Active record, active total increased |
| Released | Active record with matching payee and principal | Released; active decreases, payee credit/unpaid increase |
| Refunded | Active record with matching payer and principal | Refunded; active decreases, payer credit/unpaid increase |
| Withdrawn | Owner credit covers and, under this full-credit method, equals amount | Owner credit consumed; unpaid decreases; recipient is recorded separately |

The indexer does not infer transaction caller authorization from an event alone; it relies on the verified contract behavior and later reconciliation. It can still reject impossible sequences, wrong stored party/amount, repeated settlement and negative credit. A well-shaped event for a missing ID is not a valid state transition.

For a worked diagnostic, imagine a projection has unpaid total 12, assigning 5 to Dana and 7 to Eli, while the pinned contract assigns 7 to Dana and 5 to Eli. Total equality conceals a recipient bug. Investigate decoded indexed-field order and owner/recipient mapping before assuming an RPC outage. Independent expectations should include ownership and intermediate states, not only final aggregate zero.

## 10.2.4 — Checkpoint H: one accepted prefix, one commit

Persist raw journal entries with a unique chain/deployment-scoped event identity. Duplicate delivery with identical payload must not repeat effects. A conflicting payload at an existing identity stops the batch. Either update projections only for newly inserted evidence or rebuild deterministically from the accepted journal. Do not mix those approaches in a way that adds old credits twice.

Journal insertion, persisted projection changes and checkpoint advancement form one SQLite transaction. Inject an exception after some writes but before commit; reopening must show the prior journal/projection/checkpoint together. An empty range still updates a checked end-block reference. Store uint256 amounts losslessly as decimal TEXT and perform accounting with Python integers; avoid SQL numeric coercion or floating-point ETH arithmetic.

Use saved fixtures for valid sequences, duplicate delivery, malformed words, unknown IDs, impossible settlement, a large uint256 amount and failure halfway through an import. These are student-created test inputs, not hidden production dependencies. You can produce fixtures by recording your own local contract or construct clearly labeled synthetic records from the taught schema. Synthetic records test decoder/projector behavior, not actual inclusion.

## 10.2.5 — Checkpoint I: recover and verify the same snapshot

Before resume, compare the stored checkpoint hash at its height. A mismatch under a valid creation identity triggers your documented short-chain rebuild policy. A missing/mismatched deployment refuses recovery under the old manifest. Preserve before/after history evidence, including the common deployment and replacement suffix. Deleting the database and redeploying cannot prove this property.

The verification command must display indexed height/hash, deposit records, per-owner credit, active principal and unpaid total. At the indexed height, query corresponding getters with the ABI signatures documented in `design.md`. Check the block hash before/after the getter read set; if it changed, discard the comparison. Show mismatches by record/field/expected/observed value and show lag from the current head.

A pinned comparison with the endpoint is not independent cryptographic verification of its honesty. A successful reconciliation also cannot detect every bug if the contract and projector share the same wrong model. Compare both with manually derived state tables and tests whose expectations were written before execution.

## Testing the integration without hiding the student's work

Start with a manually decoded log from a known successful local operation. Compare it with the getter at that block. Then import a short range twice and compare row counts, credits and checkpoint. Next import an empty range, inject a batch failure, replace a suffix and finally reset the whole node. Each experiment isolates a different guarantee: parsing, idempotency, empty-progress accounting, atomicity, canonical recovery and identity refusal.

Do not debug all layers at once. If decoding fails, test the saved record without RPC. If projection differs, replay a minimal event sequence. If database state differs from in-memory expectation, inspect transaction boundaries. If a getter differs only at latest, first align the block context. A printed progress message must reflect a committed transaction, not a line reached before commit.

Before the [exercise](exercises/lesson02/lesson02.md), explain why a duplicate Withdrawn can corrupt credit, why wrong-owner totals can match, and why a reset differs from a retained-deployment reorg. Next: [verification and handoff](lesson03-final-verification-and-handoff.md). References: [Python sqlite3](https://docs.python.org/3/library/sqlite3.html) and [Ethereum JSON-RPC](https://ethereum.org/developers/docs/apis/json-rpc/). Use the source-verification/version discipline from Module 00 when modifying dependencies.
