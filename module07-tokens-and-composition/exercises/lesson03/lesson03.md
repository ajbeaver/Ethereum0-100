# Exercise 7.3 — External dependencies

**Textbook:** [External dependencies](../../lesson03-external-dependencies.md)

## A — Predict

A token reports success on a 100-unit deposit while the vault's balance rises by 97. Predict the unfunded obligation if credited from the request and identify the violated property.

## B — Compare two support policies

In a fresh Forge project, independently create a local fee-taking token double that delivers 97 for a requested 100. Build one caller that rejects when received delta differs from the request and another that credits the observed supported delta. Test strict rejection/rollback and delta-policy accounting with a named depositor; verify another user's credit is unchanged. Include an ordinary exact-transfer successful case so rejecting everything is not accepted as a safety fix.

State the interface and behavior deliberately omitted by your teaching doubles. In `asset-policy.md`, identify balance-reporting, future-rebase, callback and upgrade assumptions that a delta check does not establish. Explain who could change a hypothetical proxy/oracle dependency and what evidence/policy would need refreshing.

## C — Challenge a dependency claim

Compare “calls the known interface” with “satisfies the behavior this accounting requires.” Give a concrete failure mode and one test or bounded source check that addresses it. An optional bounded source check may read the pinned SafeERC20 failure/return-handling implementation linked in §7.3.3; no proxy implementation is assigned.

Prerequisites: 7.3 §1–2 teaches fee/delta/rollback methods, §3 doubles/return failure, §4 changing dependencies/oracle freshness and §5 support policy. Save predictions, commands/output and reasoning in `lesson03-answers.md`; keep implementation/tests separate. Do not deploy the teaching doubles publicly.

Completion requires retained predictions, reproducible evidence, justified conclusions and an explanation of discrepancies. No completed student solution is supplied.

**Status:** Not submitted
