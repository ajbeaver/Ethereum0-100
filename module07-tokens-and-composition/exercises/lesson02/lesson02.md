# Exercise 7.2 — ERC-721 ownership and callbacks

**Textbook:** [ERC-721 ownership and callbacks](../../lesson02-erc-721-ownership-and-callbacks.md)

## A — Predict

Alice approves Bob for ID17 only and then transfers it to Carol. Can Bob reuse that old approval? Does Alice's separate operator approval automatically grant authority over Carol's newly owned token?

## B — Implement a bounded ownership fixture

In a fresh local Forge project, build your own ownership ledger for IDs17 and18, with owner lookup, token-specific approval and caller-authorized transfer. Prove authority for one ID does not authorize the other, transfer clears token approval, and a rejected transfer preserves owner/count/approval. State which operator, interface-discovery, metadata and safe-receiver requirements your simplified fixture omits.

Then, in `receiver-notes.md`, specify a rejecting-receiver test using the pinned established implementation demonstrated in §7.2.3: call safe transfer, identify the hook/error, assert unchanged ownership and explain which application state must be consistent during the callback. You may implement this extra test, but the exercise only requires the test design; the assessment later implements receiver behavior.

## C — Reason about custody

Why can the correct receiver selector coexist with malicious callback logic? Explain why token counts alone are insufficient for a custody claim.

Prerequisites: 7.2 §1–2 for identity/authority and fixture state, §3 for complete hook/test demonstration, §4–5 for limits/diagnosis. Save predictions, implementation/test evidence and reasoning in `lesson02-answers.md`, with source/tests separate. No NFT purchase or public transaction is required.

Completion requires retained predictions, reproducible evidence, justified conclusions and an explanation of discrepancies. No completed student solution is supplied.

**Status:** Not submitted
