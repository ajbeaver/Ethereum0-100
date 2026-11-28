# Exercise 9.1 — Verify a deployment before any write

**Textbook:** [Verify a deployment before any write](../../lesson01-network-and-deployment-identity.md)

## Starting state and prerequisites

Complete Lesson 9.1, Module 03 Counter deployment and Module 08's Python RPC/file bridge. Recreate the textbook Counter in a new demonstration project if earlier files are unavailable. Use separate loopback nodes; do not connect a funded wallet.

## A — Predict

Two nodes share a configured chain ID and first account. Counter exists only on one. Predict which checks expose the difference, and why matching nonempty runtime code still would not prove identical initialization/history.

## B — Implement the guard

Create `check_deployment.py` and a JSON manifest generated from your actual local Counter. Validate structure, chain ID, creation receipt/address/status, current creation block hash and runtime code hash. Preserve compiler/target/source/constructor evidence. Use Cast via a subprocess argument list for Keccak if desired; no keys belong in the manifest.

Run the verifier on the expected node, on a second node with different chain ID, and after restarting the original node with the same ID but no redeployment. Include a deliberately altered expected code hash or creation hash and show refusal. Clearly distinguish mismatch from unavailable evidence. No validation path may send a transaction or automatically alter the expected manifest.

Record before/after block/nonce observations plus the request/code-path audit supporting read-only behavior. Use explicit paths/URLs instead of relying on inherited terminal variables.

## C — Explain and submit

Why should identity checks precede simulation and signature preparation? What trust in the provider remains after they pass? Save manifest, verifier, test evidence and `lesson01-answers.md` beside this specification. Prerequisites: §9.1.1–2 identities/schema, §9.1.3 capture, §9.1.4 Python/check semantics, §9.1.5 negative experiments and §9.1.6 signing boundary.

**Status:** Not submitted
