# Lesson 0.1 — Follow an intent through Ethereum

**Module:** [00 — Orientation](README.md)\
**Prerequisites:** Read the course introduction. You need a browser and a place to write notes. No wallet, node, cryptography course, Solidity, or installation is required.

## Learning objectives

Explain the difference between state and history, authorization and observation, execution and consensus, and an interface and its implementation. Follow a user's request across the ecosystem and identify who can fail, mislead, censor, or change behavior at each boundary.

## 0.1.1 — The shared object we are trying to maintain

Imagine several organizations keeping copies of an account ledger. Receiving the same requests is insufficient: if one copy spends the same funds twice and another rejects the second spend, they disagree. They need rules for both the order of operations and the result of applying them. Ethereum combines a replicated execution system with a mechanism for agreeing on history.

**State** is information needed to evaluate the next operation: account balances and persistent contract data, for example. **History** records accepted operations and their ordering. A balance of five does not tell you whether the account received five once or received ten and spent five. An **account** is an object identified by an address in that state. ETH is the native asset; a **smart contract** is a program associated with an account that can maintain persistent data. It runs when invoked, rather than continually watching for events in the background.

A **transaction** is an authorized request for execution, such as sending ETH or calling a contract. **Execution** applies its instructions to a state under the network's rules. **Validation** checks whether a transaction or block obeys those rules. **Consensus** determines the accepted history among competing valid candidates. Correct execution does not mean the application did something wise: a program can faithfully execute a badly designed withdrawal rule.

A **block** groups ordered transactions and refers to an earlier block. A **receipt** records the outcome of an included transaction. **Inclusion** means appearing in a block. **Finality** is stronger consensus evidence about whether history can be reversed under specified assumptions. Module 01 develops these mechanisms; for now, do not collapse “the interface displayed success,” “included,” and “finalized” into one claim.

## 0.1.2 — Bytes, identifiers, and authority

Computers transmit bytes. A **bit** has two possible values; a **byte** contains eight bits. Hexadecimal uses digits `0–9` and `a–f`, so two hex digits represent a byte. The prefix `0x` marks hex notation. Thus `0x2a` is one byte with decimal value 42, while `0x` denotes no bytes. A long hex-looking string could be an address, signature or hash; its appearance alone does not establish its role.

A **hash function** maps bytes to a fixed-size digest. Hashes help identify content and detect changes. They do not prove that the content is true. A **digital signature** binds data to signing authority under a cryptographic verification rule. It does not hide the data. A **private key** is secret signing material; an **address** is a public account identifier. Reading an address's balance requires neither its key nor permission from its owner. Lesson 1.1 explains the key/public-key/address relationship rather than expecting you to infer it.

A signature's meaning depends on the data and verification context. “Sign in,” “authorize a delegation,” and “send this transaction” may use related cryptography but grant different authority. Never infer permission to transfer assets merely because a signature is valid. A wallet must present what is being authorized, and the receiving application must enforce the intended scope.

An **interface** specifies how components communicate: inputs, outputs and rules. An **implementation** is the software realizing it. Two clients can implement the same interface, yet one may contain a bug. Conversely, a successful request through an interface says little about whether the implementation or service is trustworthy.

## 0.1.3 — Who does what?

An application **UI** gathers user intent. A **wallet** manages account access and helps construct or authorize operations. A **signer** performs the cryptographic authorization; it might be hardware or software separate from the UI. An **SDK** is a software library that helps an application encode requests and interpret responses. Neither an SDK nor a wallet is necessarily a node.

**RPC** means remote procedure call: a request/response interface to a service. An **RPC provider** runs the service your application contacts. A **node** maintains a chain view and participates in the network. Modern Ethereum nodes pair an **execution client** with a **consensus client**. Execution checks transactions and computes state; consensus tracks the accepted proof-of-stake history. The **Engine API** connects those client roles; it is different from the public-facing JSON-RPC interface used by application tools. A **validator** adds staking-based duties such as proposing blocks and attesting, meaning signing observations/votes about the chain. A node can verify without taking on validator duties. [Node architecture](https://ethereum.org/developers/docs/nodes-and-clients/node-architecture/)

Different teams maintain implementations. Examples include Geth, Nethermind, Besu and Reth for execution, and Lighthouse, Teku, Nimbus and Lodestar for consensus. These names identify software projects, not different currencies or separate consensus rules. **Client diversity** reduces dependence on a single implementation, although it does not eliminate common specification errors. Consult the [client directory](https://ethereum.org/developers/docs/nodes-and-clients/) rather than assuming a permanent list or choosing by popularity alone.

A **compiler** turns contract source into executable bytecode. A **development framework** manages builds and tests; this course uses Foundry. **Anvil** simulates a local development chain, **Cast** queries and sends requests, and **Forge** builds/tests contracts. An **explorer** presents indexed chain information. An **indexer** reads chain evidence and builds an application view. An explorer page or database row can be stale even while the underlying chain is healthy.

## 0.1.4 — Worked journey: reading and then changing a record

Consider a fictional reservation service. Mira wants to inspect a contract's recorded reservation count, then submit a reservation. The following diagram shows responsibilities, not a promise that all requests use one network route.

```text
Read:   user → application/SDK → provider → execution client → state answer
Change: user → wallet/signer → provider/pool → payload construction
        → consensus proposal → peers validate → selected history
        → receipt/state → indexer → application display
Within a node: execution client ↔ authenticated Engine API ↔ consensus client
Validators add proposal/attestation duties; indexers build derived views.
```

For the **read**, the application asks an endpoint for a value at a selected chain state. No signature is necessary. Suppose it displays `12 at block 80`. That is a state observation, not proof that Mira owns anything or that the number is still 12 at the head. The provider may be stale or the application may be querying the wrong contract. A helpful display includes the network and observation context.

For the **change**, the application constructs a transaction with a destination, data identifying the requested operation, and possibly ETH value. Mira's wallet shows those terms and obtains authorization. The request is submitted to a node and may enter a **pending pool**, a collection of not-yet-included transactions. Propagation and block construction happen across the network; submission to one service is not a delivery guarantee. Once included, execution produces a receipt and resulting state. Other nodes independently check the rules rather than trusting the UI's description.

Suppose the UI says “reserved,” but the only evidence is a returned transaction hash. The display is ahead of its evidence. The hash identifies a transaction; it does not establish successful execution. Suppose instead the receipt reports success, yet the contract allowed an unrelated account to replace Mira's reservation. Execution may be valid while the application policy is unsafe. The remedy depends on which boundary failed: better polling cannot fix a broken authorization rule.

To analyze a boundary, name four things: the input crossing it, the party controlling it, the guarantee expected, and the evidence used to check that guarantee. At wallet → provider, for example, authorized transaction bytes cross a service boundary. The provider can delay or withhold forwarding but cannot normally change signed fields without invalidating the signature. It can still give misleading status answers. Signature integrity and reliable delivery are separate properties.

## 0.1.5 — Adding a rollup changes the path

**Layer 1 (L1)** is Ethereum's base network. A **rollup** executes transactions in another environment and uses L1 contracts/protocol facilities for settlement and data publication according to its design. A **sequencer** orders rollup transactions. Early sequencer acknowledgements can arrive before L1 settlement evidence. **Optimistic** systems allow disputes against incorrect claims; **validity-proof** systems verify proofs of specified computation. A proof of computation is not automatically privacy or a guarantee that users can obtain all needed data. [Scaling overview](https://ethereum.org/developers/docs/scaling/)

**Data availability** asks whether the data needed to reconstruct or check a result can be obtained. **Settlement** concerns which results the settlement system accepts. A **bridge** coordinates assets/messages across environments. An **upgrade authority** is a party or mechanism able to change a component's logic. These are distinct trust boundaries: valid execution does not remove sequencer outages, withheld data, compromised administrators or bridge defects.

Extend the earlier journey: a reservation reaches a sequencer, executes on L2, and later has relevant evidence accepted on L1. Moving funds back may require further proof/dispute/claim stages. A successful L2 transaction cannot establish all those stages. Do not treat “EVM compatible” as “same fees, finality, administrators and withdrawal rules.” Module 09 investigates those differences without adding a bridge to Lab Escrow.

## 0.1.6 — Misconceptions and research troubleshooting

A wallet connection does not grant all possible spending rights, but a separate authorization may grant substantial rights. A public read does not need a secret. Running a node does not require staking. An indexer is a derived view, not the consensus mechanism. A local simulator is useful for execution experiments, not evidence of mainnet settlement guarantees.

When documentation uses “client,” ask whether it means application code, an execution client or a consensus client. When it says “confirmed,” ask what observation supports that label. If two pages appear inconsistent, first compare their network, version, date and purpose. A provider's marketing page and a protocol specification may be discussing different guarantees.

For a source note, record title, URL, retrieval date, relevant heading, claim and limitation. For GitHub source, use the file view's History to locate a revision and a link containing a commit identifier. You can read without signing in; if a rendered view fails, try its Raw view. If access remains unavailable, use the chapter's explanation as your course baseline and explicitly record the missing external verification rather than inventing a quotation.

## 0.1.7 — Who gets a transaction into a block?

A transaction pool is not a globally synchronized queue. Execution clients receive, check, retain and propagate requests under local admission and replacement policies. A node may classify a transaction as ready or queued behind a missing nonce. Private submission channels can supply transactions to builders without exposing them in every public pool. Therefore, one endpoint's pending list is evidence about that endpoint, not a census of everything competing for inclusion.

A **block proposer** is the validator selected for a slot, a scheduled consensus opportunity. A **builder** assembles an execution payload: an ordered transaction list and the execution results/metadata needed for a block. Building requires more than sorting hashes. Candidates must obey sender nonce, balance, gas and execution rules against a parent state. Validators and receiving nodes still check validity; an attractive bid cannot authorize an invalid state transition.

The proposer can use a locally built payload or external builder infrastructure. In deployed external proposer-builder separation, software such as MEV-Boost obtains bids through **relays**, services that mediate builder/proposer interaction. In the typical blinded flow the proposer signs a commitment/header before receiving the complete payload; relay validation and timely payload delivery are additional trust and availability assumptions. This is an infrastructure practice, not a requirement that every Ethereum proposer use a particular company or relay. A signed beacon proposal contains consensus data and an execution payload. Peers check consensus conditions and execution validity, then chain-selection and finality rules determine its place in history. [MEV-Boost overview](https://docs.flashbots.net/flashbots-mev-boost/introduction)

**Transaction ordering dependence** means valid orders can produce different application results. If two users each request the last ticket, only the one executed first may succeed. A transaction's arrival at your provider does not reserve its execution position. **MEV** concerns value available through inclusion, exclusion or ordering choices beyond ordinary block rewards. Some strategies exploit timing around other transactions; others perform useful arbitrage but still create competition for ordering. **Censorship resistance** concerns whether valid requests can get included despite parties seeking to exclude them. Neither a high tip nor a relay brand is a complete inclusion guarantee. [MEV background](https://ethereum.org/developers/docs/mev/)

For a worked analysis, two ticket transactions are both correctly signed and individually affordable against the same initial state. A builder executes Noor's request first, leaving no ticket for Lee. Lee's attempt can be included and revert while consuming gas. Consensus can accept that valid block: consensus did not promise Lee first-come-first-served service. If your application needs fairness or a maximum acceptable price, it must express relevant conditions in its rules, not assume a fair public queue. Later security lessons examine ordering threats without requiring advanced auction theory.

The Merge replaced proof-of-work block production with proof-of-stake proposal duties while retaining execution history. External builders/relays address specialized construction markets; they are not a return to mining. Proposed **enshrined PBS** would encode additional separation in protocol rules. As of the dated course sources it is planned work; external MEV-Boost practice and proposed EIP-7732 are not the same deployed mechanism. See [Lesson 0.3](lesson03-specifications-and-roadmap.md) for status evidence.

A useful boundary map now includes pool admission, candidate ordering, relay delivery and proposal validation. Ask which party can delay inclusion, which can change an unsigned candidate order, and which signed commitments constrain changes. Anvil can demonstrate pools and controlled order, but cannot reproduce distributed proposer duties, real relay auctions or mainnet finality. [Lesson 1.3](../module01-foundations/lesson03-blocks-and-finality.md) develops that distinction through local and public read-only investigations.

### Check before the exercise

Explain why a proposer, builder and relay are different roles, and why a valid included transaction can fail an application condition. Does a missing public-pool entry establish censorship? What additional evidence would you seek?

## Knowledge checks

1. Can two histories produce the same balance? Construct a small example. Revisit §0.1.1.
2. Why can an unsigned read be legitimate while an unsigned state change is not? Revisit §0.1.2–4.
3. Where could a reservation be delayed without its signed destination changing? Revisit §0.1.4.
4. Which new assumptions appear when a sequencer and bridge are introduced? Revisit §0.1.5.

Explain each answer before starting the [independent exercise](exercises/lesson01/lesson01.md). Return to the [module index](README.md) for progression.
