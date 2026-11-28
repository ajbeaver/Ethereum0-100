# Lesson 0.2 — How architectural decisions became today's constraints

**Module:** [00 — Orientation](README.md)\
**Prerequisites:** [Lesson 0.1](lesson01-architecture-and-trust.md): state, execution, consensus, signatures and rollup boundaries.

## Learning objectives

Explain an architectural transition through its problem, decision, tradeoff and present consequence. Interpret historical sources without importing obsolete assumptions into a new system. Distinguish changing protocol rules from changing an application's code.

## 0.2.1 — History as an engineering tool

An old design often looks strange after its constraints disappear. Judging it only against today's tools hides why it existed, while repeating it uncritically preserves assumptions that no longer hold. Use history to discover a dependency: what had to be true for a decision to work, and is that still true?

A **protocol upgrade** changes the shared rules nodes implement. A **hard fork** introduces rules that require coordinated adoption for participants to remain on the same upgraded history. It does not mean every upgrade creates two enduring communities. An application upgrade changes one application's behavior, possibly through an administrator-controlled mechanism. These have different authority and compatibility consequences. A **compatibility assumption** is something existing software expects to remain valid across a change.

For each case, write a causal chain: original problem → decision → newly introduced cost or risk → consequence for a developer now. “Ethereum got faster” is too vague to explain which component improved or what remains constrained. “The network made data publication cheaper, but this does not guarantee the application can retrieve that data forever” is a useful engineering distinction.

## 0.2.2 — Programmable shared execution

A conventional application server decides its own database updates. Ethereum's general-purpose execution model lets independently operated nodes reproduce updates to shared application state. **Deterministic** execution means the same specified inputs and starting state produce the same result. It cannot depend on one server's private clock, a website's current response or a random number obtained without a shared rule.

The EVM is the abstract machine specifying contract execution. **Gas** meters resource consumption so a transaction cannot demand unbounded computation at others' expense. This design permits applications to compose through contract calls, but shared execution also makes resource limits and adversarial interaction part of ordinary application engineering. A program called from your program may be controlled by someone hostile.

The contemporary consequence is not “put every computation onchain.” Identify what must be agreed on, what can remain offchain, and how onchain code checks externally supplied claims. Contract data is not secret merely because a source variable is marked private; that keyword concerns program access, not encryption of the replicated state. The [original whitepaper](https://ethereum.org/whitepaper/) explains the programmable platform's motivation, but its consensus and scaling discussions are historical rather than a current implementation guide.

## 0.2.3 — The DAO fork: execution and social legitimacy

An application can lose funds while the nodes correctly follow its code. After the DAO failure, a contentious intervention moved selected balances through a fork-specific state change. [EIP-779](https://eips.ethereum.org/EIPS/eip-779) documents the state intervention rather than new ordinary transaction instructions. The engineering question is who decides which rules and resulting history participants recognize.

Recovery and continuity were weighed against expectations that accepted execution would not be selectively revised. Participants could disagree about the intervention, and persistent disagreement could sustain different histories. This is why social governance cannot be reduced to “the EVM decided.” A node executes its configured rules; communities decide which software/rules to adopt.

For today's developer, emergency recovery is not a free protocol service. Design authorization, loss containment, disclosure and recovery policies deliberately. An administrator key creates its own trust boundary. Chain identity matters when histories diverge: an address string alone does not identify an application across networks. Module 09 develops deployment identity and replay protection, which limits where authorizations can be reused.

## 0.2.4 — Worked analysis: gas repricing

A **denial-of-service attack** attempts to make a system unavailable or too costly to operate. If an instruction costs little gas but forces substantial disk work, an attacker can buy disproportionate load. Raising the block gas limit would allow more of that load, not repair the pricing mismatch.

The four-question analysis of [EIP-150](https://eips.ethereum.org/EIPS/eip-150) is:

| Question | Worked reasoning |
|---|---|
| Original problem | Some state-access operations were underpriced relative to node resource cost, allowing damaging workloads |
| Decision | Reprice affected operations and adjust how gas is forwarded to nested calls |
| Tradeoff | Better resource protection changes assumptions made by existing programs about the cost and available gas of calls |
| Present consequence | Treat gas schedules as versioned protocol behavior; test calls under the intended execution rules rather than assuming an old fixed budget is permanently sufficient |

The historical values in the proposal demonstrate the change, not today's entire gas schedule. A **nested call** occurs when contract execution invokes another account's code. Its gas budget limits what that invoked code can do. You do not need to implement gas forwarding now to see the compatibility risk: a call that previously had enough resources can behave differently after repricing.

This example separates mechanism from moral. “Use gas carefully” does not tell you what to verify. “Test the payout recipient path on the supported hardfork and handle failure without losing its claim” identifies an observable obligation. Later security lessons provide that implementation context.

## 0.2.5 — London: structure the fee market, do not abolish scarcity

Before EIP-1559, transaction bidding relied on a first-price auction: users bid and included transactions paid their bid. Uncertain demand made fee selection difficult. London introduced a protocol-adjusted **base fee**, which is burned, plus a priority fee and user-selected caps. Burning removes ETH from circulation rather than paying it to the block producer. The upgrade is deployed; the [fork history](https://ethereum.org/ethereum-forks/#london) locates its activation. [EIP-1559](https://eips.ethereum.org/EIPS/eip-1559)

The new mechanism improves the structure of fee estimation but does not create unlimited capacity. When demand rises, the base fee can rise. A generous maximum fee is willingness to pay, not necessarily the amount charged. A transaction's ETH value, the amount of computation and the price per unit of computation remain different quantities. Module 1.2 works through the arithmetic using receipts.

A modern interface should therefore distinguish “send this amount” from “allow this fee cap,” and actual execution cost from a quoted maximum. Historical references to miners in EIP-1559 describe the era in which it was written; mainnet block production now uses proof of stake.

## 0.2.6 — Beacon Chain, Merge and withdrawals

**Proof of work** selected block production through costly computational work. **Proof of stake** uses stake-backed validator duties, with rewards and penalties under consensus rules. To change consensus while retaining the running execution environment, the Beacon Chain first operated separately, then joined Ethereum's existing execution history at the Merge in September 2022. Existing accounts, applications and balances continued. Withdrawals of staked ETH arrived later with Shapella; the Merge itself did not include that functionality. [The Merge](https://ethereum.org/roadmap/merge/), [upgrade timeline](https://ethereum.org/roadmap/)

The tradeoff involves more than energy usage. Validators and their operators take on signing and availability duties; client coordination and staking incentives matter. The system distinguishes execution validity from the consensus process selecting history and finalizing checkpoints. A checkpoint is a designated chain reference used by consensus; Lesson 1.3 explains why finality is not just a UI timer.

For developers, mining setup is unnecessary background work for current mainnet applications. Learn EL/CL responsibilities, consensus-aware confirmation policy and failure reporting instead. A contract deadline still does not run a background timer. A transaction executes against a block context regardless of which historical consensus mechanism selected the block.

## 0.2.7 — Rollups, blobs and sampled availability

Scaling everything by demanding more work from every node can make independent verification harder to afford. Rollups move execution into another environment while using L1 for defined settlement and data facilities. That introduces sequencing, proof/dispute, bridge and upgrade assumptions rather than eliminating them.

Dencun introduced **blobs**, a temporary data-publication format intended for rollup use, with a separate fee market. Blob content is not ordinary EVM-readable calldata, although commitments to it can be accessed. A **commitment** is a cryptographic binding to data; it is not the data itself. Data availability and long-term archival access are different requirements. [EIP-4844](https://eips.ethereum.org/EIPS/eip-4844), [Dencun](https://ethereum.org/roadmap/dencun/)

Fusaka subsequently deployed **PeerDAS**, peer data availability sampling. Sampling and data-distribution rules let nodes check availability while handling subsets of data instead of every node downloading all blob data. This involves networking and cryptographic assumptions that advanced study must unpack. It does not mean a random missing application file is safe to ignore. [EIP-7594](https://eips.ethereum.org/EIPS/eip-7594), [Fusaka](https://ethereum.org/roadmap/fusaka/)

A developer consequence: an L2 receipt, L1 data publication and a completed withdrawal answer different questions. Also, storing a reference to data is insufficient if the application needs a durable copy after protocol retention ends. Keep architecture claims tied to the actual rollup and version; “uses Ethereum” is not a complete security argument.

## 0.2.8 — Programmable accounts

A plain **externally owned account (EOA)** authorizes transactions with its key. A **contract account** can implement programmable behavior. Wallet features such as batching, recovery and sponsored fees need more than the simplest key-controlled transaction flow.

**ERC-4337** defines contract-account infrastructure using **UserOperations**, requests bundled into transactions by **bundlers** through an **EntryPoint** contract. A **paymaster** can participate in paying fees subject to its rules. This is higher-level infrastructure rather than a new consensus transaction type. Support depends on concrete deployments and services. [ERC-4337](https://eips.ethereum.org/EIPS/eip-4337)

Pectra deployed EIP-7702, allowing an EOA to authorize code delegation: its address can refer execution to designated code. Signing such authority introduces risks beyond inspecting an ordinary payment amount. The existence of an EOA key does not universally imply empty code. Contract wallets also mean a legitimate application's immediate caller can be code, not an ordinary EOA. [EIP-7702](https://eips.ethereum.org/EIPS/eip-7702), [Pectra](https://ethereum.org/roadmap/pectra/)

Flexibility adds validation and dependency boundaries. A “smart account” label does not establish safe recovery or delegation. The core course uses plain local accounts first, then teaches calls and authorization; the advanced roadmap covers implementation. Proposed future account changes must remain separate from these deployed mechanisms.

## 0.2.9 — Reading old sources without inheriting old mistakes

For any old tutorial, ask which network, compiler, execution target and client version it assumes. A compiler version is not a mainnet activation date. A supported EVM target is a code-generation compatibility choice. The course's Cancun target can remain useful without describing every production feature today.

When a source lists a date, determine whether it is publication, proposal creation, scheduled activation or observed activation. Never infer current gas prices or validator populations from a historical example. If an obsolete mechanism is not needed to explain present security or compatibility, defer it. Independent engineering benefits from causal history, not an encyclopedia of old commands.

## Knowledge checks

1. Why is a faithfully executed application failure different from invalid execution? (§0.2.2–3)
2. Explain why resource repricing can improve resilience while breaking a software assumption. (§0.2.4)
3. Why needn't EIP-1559 keep fees low under heavy demand? (§0.2.5)
4. Which happened separately: changing consensus and enabling staking withdrawals? (§0.2.6)
5. Why is a commitment insufficient for durable data access? (§0.2.7)
6. What does programmable account support change about an empty-code heuristic? (§0.2.8)

Continue with the [independent exercise](exercises/lesson02/lesson02.md), then [Lesson 0.3](lesson03-specifications-and-roadmap.md).
