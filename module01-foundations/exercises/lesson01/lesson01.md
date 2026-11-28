# Exercise 1.1 — State and accounts

**Textbook:** [State and accounts](../../lesson01-state-and-accounts.md)

## Readiness and starting state

Complete Lesson 1.1, including its worked observation and knowledge checks. Use a fresh idle loopback Anvil node from [setup](../../../setup.md), with no transfers or deployments during this exercise. Set `RPC_URL`, `ALICE`, and `BOB` in your working terminal. Record Foundry versions. No signing, Solidity, deployment, or cryptography implementation is required. Take the time needed to explain your evidence; there is no word limit.

## Part A — Predict before querying

A fresh Anvil node returns `0x` from `cast code` for both Alice and the address `0x000000000000000000000000000000000000bEEF`, which we have not deliberately used in this run.

1. Predict what balance queries might reveal that code queries do not. Identify a conclusion those observations still cannot support.
2. Explain whether an observer can practically derive a signing key from an address, balance, or empty code. Use the key → public key → address model and distinguish computation from finding a published development key.

Save these predictions before collecting your observations. Prerequisites: textbook §1.1.3–1.1.6.

## Part B — Collect and interpret a consistent snapshot

Create `accounts.tsv` yourself with these columns, in this order: `chain_id`, `block_number`, `address`, `balance_wei`, `code`. Use literal tabs and three data rows: Alice, Bob, and the address in Part A. Do not populate it from the textbook's illustrative output.

- Obtain chain ID and block number from the node independently of the address. Select one height, and use `--block` for every balance and code read.
- In your answer file, retain the RPC URL, selected block hash, tool versions, starting-state description, exact commands, and their actual outputs. Explain where each TSV field came from.
- Explain why the apparently unused address can be represented with zero balance if that is what you observe. Distinguish returned state values from claims about ownership, key existence, or past activity.
- Compare results with your predictions. Investigate discrepancies rather than editing predictions to match.

Prerequisites: textbook §1.1.4–1.1.6, including the TSV schema and troubleshooting. If installed syntax differs, consult the relevant `cast ... --help` and cite the option used. No further external research is required.

## Part C — Design an observation handoff

Two colleagues run Anvil with the same deterministic accounts, initially using different chain IDs. You must hand off your account snapshot so another learner can locate its source and judge whether it still describes the running lab.

Propose the metadata and verification steps you would include. For each, explain what ambiguity it resolves and what it cannot guarantee. Then consider a restart that reuses the original chain ID and addresses: which saved claims need rechecking? Distinguish a locator from evidence of the observed state. Do not deploy a contract or design a production network-verification system.

Prerequisites: textbook §1.1.6–1.1.7. Deployment records are previewed there; collecting one belongs with actual deployment in Module 03.

## Submission and self-check

Save `accounts.tsv` and `lesson01-answers.md` beside this specification. Keep four distinct sections in your answer file: predictions written beforehand, commands and observed outputs, interpretation and discrepancies, and the Part C design rationale. Textbook output illustrates expected behavior; it is not evidence from your run. No source implementation is requested.

- [ ] The three TSV rows use the required schema, one selected height, and integer wei.
- [ ] Another learner can identify my endpoint and block context and audit each row against captured output.
- [ ] I justify key-security claims using the taught model and state its assumptions.
- [ ] I separate observed facts from unsupported ownership and history claims.
- [ ] My handoff addresses both different networks and reused identifiers after restart.

Completion requires defensible reasoning as well as correctly executed commands. If a check fails, revisit its prerequisite section and repeat the relevant observation.

**Status:** Not submitted
