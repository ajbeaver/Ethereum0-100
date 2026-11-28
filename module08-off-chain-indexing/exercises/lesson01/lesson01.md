# Exercise 8.1 — Filter, decode and order independent evidence

**Textbook:** [Filter, decode and order independent evidence](../../lesson01-reading-and-decoding-logs.md)

## Starting state and prerequisites

Complete §8.1.1–6 and the JSON/Python checks from setup. Work in this exercise's own directory; do not overwrite a prior student's project. The independent schema is `ReadingSet(uint256 indexed id,address indexed writer,uint256 value)` from Module 04. The worked chapter uses Sampled instead.

## A — Predict

Two contracts emit the same signature and their logs arrive out of chain order. Predict why topic-zero filtering alone and textual hexadecimal sorting can each give a plausible but incorrect result. Identify which source fields let you detect the problem.

## B — Construct evidence and implement

Create a clearly labeled synthetic `logs.json` containing at least four ReadingSet-shaped records: two intended-emitter records in scrambled order, one other emitter, and one unrelated signature. Pick your own distinct IDs/values/addresses and include block/transaction/log positions and fixed-width block/transaction hashes. Construct ABI words using §8.1.4's integer/address rules; compute topic zero using Cast. Synthetic provenance does not claim actual inclusion.

Write `read_logs.py` with separate loading, validation/decoding and sorting functions. Select the intended emitter/signature, validate exact topic/data widths and address padding, decode IDs/writers/values, and output numeric chain order. Add a malformed topic/data variant and show a clear rejection rather than zero coercion. Keep the original fixtures and test outcomes.

Also make one read-only `eth_getLogs` request against a fresh local node using §8.1.3's filter. An empty successful result is acceptable when no demonstration feed is deployed; record the request/context and explain what it does not establish. If you want live nonempty logs, recreate the complete textbook SignalFeed separately and use its Sampled schema for that network experiment; do not claim those logs use ReadingSet.

## C — Design reasoning and submission

Explain why retrieval failure must not become an empty checkpointed range and why correct decoding cannot authenticate a dishonest emitter/provider. Save predictions, commands/outputs, provenance, decoder decisions and answers in `lesson01-answers.md`, with your `logs.json`, `read_logs.py` and tests. Prerequisites: §8.1.1 for RPC/errors, §8.1.2–4 for source/schema and §8.1.5 for ordering and §8.1.6 for independent assertion/rejection tests. No external research or completed implementation is supplied.

**Status:** Not submitted
