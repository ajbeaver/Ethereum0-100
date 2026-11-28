# Exercise 2.1 — JSON-RPC requests

**Textbook:** [JSON-RPC requests](../../lesson01-json-rpc-requests.md)

## Readiness and starting state

Complete Lesson 2.1 and Module 01. Use a fresh quiet loopback node, raw Curl, Alice's address, and Python integer conversion. No contract or signing key is required. Readiness: you can explain URL versus request ID versus chain ID versus block argument.

## A — Predict

Classify connection refused, HTTP 200 with JSON-RPC error, and HTTP 200 with a null receipt result. Explain what each does and does not establish before making requests.

## B — Construct independent requests

Create `rpc-transcript.md` with raw Curl requests/responses for chain ID, head height, and Alice's balance at that exact height. Retain the returned quantity and use it as the explicit block argument; do not hard-code genesis unless that is the observed height. Obtain the corresponding block hash with `eth_getBlockByNumber` and retain endpoint/tool/run context. Decode chain ID, height and balance with integer arithmetic. Then invoke an invented method and compare its envelope with successful results.

Construct the balance JSON yourself from the documented signature. Do not submit the textbook's placeholder strings as evidence. Explain whether Curl transport success alone establishes method success.

## C — Apply the evidence boundary

Describe different handling for an unavailable receipt and an included receipt with status zero. Include uncertainty, polling/reconciliation, and why no balance or execution result should be fabricated.

## Submission and prerequisite check

Save Part A/C reasoning in `lesson01-answers.md` beside the specification, with `rpc-transcript.md` for evidence. Include original predictions, exact commands/output, quantity calculations and discrepancies. All operations are taught in §2.1.1–5; §2.1.6 names authoritative schemas/provider limits. Installed help is the only additional syntax research required. A corrected error can be useful evidence, but does not replace the successful pinned read.

**Status:** Not submitted
