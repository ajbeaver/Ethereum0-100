# Exercise 0.1 — Map a request and its trust boundaries

**Textbook:** [Lesson 0.1](../../lesson01-architecture-and-trust.md)\
**Starting state:** Browser and text editor only. No accounts, funds or command execution.

## A — Predict

Before consulting the external reading, consider a donation interface that reads an ETH balance, asks the user to authorize a payment, and displays “completed” as soon as a transaction hash appears. Identify which steps require authority and which only require public information. Predict two ways the display can misrepresent what happened.

## B — Investigate independently

Create `system-map.md`. Map the read and payment paths for that interface. Include user, UI/SDK, wallet/signer, provider, execution client, consensus client, validators and an explorer/indexer. Text with labeled arrows is acceptable; drawing software is unnecessary. For each interface, identify the information crossing it, who controls the component receiving it, what guarantee you rely on, and what evidence could challenge that guarantee. Explain why a node need not be a validator and why an explorer is not consensus evidence by itself.

Consult only the execution/consensus/validator responsibilities in the [assigned architecture source](../../sources.md). Record title, URL, date, relevant section and one fact you checked against your map. Do not copy the textbook's reservation diagram as your donation map.

## C — Change the architecture

Now suppose the donation is sent on a rollup and funds are later bridged to L1. Add the sequencer, proof/dispute process, settlement contract, bridge and any upgrade authority as separate roles or assumptions. Identify what an early acknowledgement leaves unknown about settlement, availability and destination completion. This is an architectural analysis, not research into a specific rollup or a live transfer.

## D — Explain inclusion and ordering

Extend the donation map with transaction-pool admission, a locally built payload and an optional external builder/relay path. Identify protocol validation versus infrastructure choices. Explain whether arrival order at one provider guarantees execution order, what a relay failure can affect, and why the proposer cannot make an invalid balance transition valid. Use §0.1.7; no market-data investigation is required.

## Completion evidence

Include your original predictions, map, source note and revised conclusions in `system-map.md`, saved beside this specification. No implementation file is requested. Check that you separated authorization, execution, consensus and display correctness rather than assigning all trust to “Ethereum.”

Prerequisites: §0.1.1–3 for terminology/roles, §0.1.4 for the boundary-analysis method, §0.1.5 for the changed path and §0.1.6 for source notes/access troubleshooting. Use the source packet's fallback when needed and label it accordingly.
