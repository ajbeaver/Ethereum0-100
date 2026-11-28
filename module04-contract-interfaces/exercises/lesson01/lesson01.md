# Exercise 4.1 — Events and receipts

**Textbook:** [Events and receipts](../../lesson01-events-and-receipts.md)

## Readiness

Complete Lesson 4.1 and Modules 02–03. Use a new independent project and fresh local node. Keep textbook SignalFeed separate from your ReadingFeed.

## A — Predict

For `ReadingSet(uint256 indexed id,address indexed writer,uint256 value)`, predict topic count/order and data length. Predict surviving logs for an included execution that emits and then reverts.

## B — Build an independent producer and decode it

Create `src/ReadingFeed.sol` with `report(uint256 id,uint256 value)` emitting the exact ReadingSet event above, using `msg.sender` as writer. No storage getter is required. Send two reports with different IDs and writers using distinct Anvil accounts. Save receipts and a bounded raw `eth_getLogs` query in `events.md`.

Decode emitter, topic zero, ID, writer and value; verify word lengths/padding and block context. Construct a filter selecting one ID and show which log matches. Explain differences from the textbook Sampled producer, including why parameter names alone do not change a signature but indexed positions change layout.

## C — Design an observer's trust boundary

Explain why an escrow indexer filters both signature and emitter, why event appearance alone does not prove matching storage, and how canonicality changes could invalidate cached logs.

## Submission and prerequisite check

Save source/configuration in your project and predictions/design in `lesson01-answers.md`, with `events.md` for transcript. §4.1.1–3 teaches schema/decoding, §4.1.4 range/topic filters, §4.1.5 rollback/identity and §4.1.6 the exact independent producer interface. The later course may use a separately supplied packet rather than assuming your implementation exists.

**Status:** Not submitted
