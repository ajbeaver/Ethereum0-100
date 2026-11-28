# Exercise 2.3 — ABI and calldata

**Textbook:** [ABI and calldata](../../lesson03-abi-and-calldata.md)

## Readiness

Complete Lesson 2.3. Cast encoding is local and needs no node or account keys. Use Bob's public address as a chosen input, not evidence of authority.

## A — Predict

Predict the byte length of one `uint256` call and which argument bytes change from 255 to 256. Then use Cast to check, preserving the original prediction.

## B — Encode and independently annotate

Create `calldata.md`. Encode `record(address,uint256)` with Bob and 257. Separate selector and words, decode the address/amount and validate padding. Repeat for `record(address,string)` with Bob and `lab`. Trace the dynamic offset relative to the argument tuple, decode its length/content and account for all padding and total bytes. Explain why the target address is not part of calldata even though an address argument is.

Do not merely paste encoder output; show how you verified it. The mixed-tuple worked example uses different types/order and contents so you must apply the layout independently.

## C — Interpret the security boundary

Explain why correctly encoded `release(uint256)` sent to an unverified target can still invoke wrong or unsafe behavior. Address target/deployment identity, schema trust and selector collisions.

## Submission and prerequisite check

Save predictions/design in `lesson03-answers.md` and annotated evidence in `calldata.md`. §2.3.1–2 teaches selectors/static layout, §2.3.3 mixed dynamic heads/tails, §2.3.4 inspection/padding and §2.3.5–6 schema/target limits. For raw bytes in the assessment, use the explicitly taught dynamic-bytes rule, not an unassigned decoder implementation.

**Status:** Not submitted
