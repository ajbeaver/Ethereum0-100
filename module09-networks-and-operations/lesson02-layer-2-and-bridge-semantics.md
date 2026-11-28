# Lesson 9.2 — Block production, network roles and rollup settlement

**Module:** [09 — Networks and Operations](README.md)

**Prerequisites:** Module 00 architecture/standards literacy, Module 01's block-formation and read-only mainnet investigation, and Lesson 9.1's identity checks. No validator infrastructure, funded wallet or advanced MEV economics is required.

## Objectives and the central distinction

Follow an operation from a transaction pool to an execution payload, proposal and accepted history; identify proposer/builder/relay trust boundaries; compare those roles with L2 sequencing; and interpret a bridge as a staged protocol rather than an ordinary transfer. A successful source execution is evidence for one stage, not every dependent stage.

## 9.2.1 — Execution validity and consensus selection cooperate

An execution client validates transaction format/authorization, maintains a local pool of candidate transactions and checks execution/state transitions. A consensus client tracks proof-of-stake fork choice and finality, communicating execution-payload requests/results through the Engine API. A validator performs signing duties: the selected proposer proposes a beacon block, and attesters vote according to consensus rules. Running a verifying node need not mean running validator signing keys. [Node architecture](https://ethereum.org/developers/docs/nodes-and-clients/node-architecture/)

A **slot** is a consensus opportunity; it can be empty. An execution **block number** counts execution blocks and is not interchangeable with slot. The execution payload contains ordered transactions, execution header information and related fields inside the consensus block. Other nodes verify both execution and consensus requirements; a proposer cannot make an invalid state transition valid merely by signing it. A valid candidate still needs chain selection, and canonical inclusion still differs from finality.

A transaction pool is a local view, not a globally synchronized queue. Different nodes see transactions at different times; some requests travel through private channels rather than the public pool. A valid nonce sequence constrains an individual sender, while the ordering among independent senders remains a selection decision. An operation that was affordable and valid in one simulation may fail after another transaction changes the state first.

## 9.2.2 — Proposer-builder separation in practice

A proposer can obtain a locally built execution payload. In widely used external proposer-builder infrastructure, specialized **builders** construct candidate payloads and bid for proposal opportunity. **Relays** mediate delivery/bids so a proposer can choose a payload commitment before receiving the full payload. This separates construction expertise from validator proposal duties but introduces service/trust assumptions. It is not equivalent to every participant simply forwarding public-pool transactions in arrival order.

A relay may be unavailable, apply inclusion policies, or fail to deliver a selected payload. A builder can influence transaction ordering/inclusion within valid rules. Operators need fallback behavior and monitoring rather than assuming the external market always supplies an acceptable payload. The fee-recipient address visible in execution data is not the validator's identity or proof that a particular relay was used. Extra data and public relay reports can be clues, not universally authenticated provenance.

**MEV** concerns value available through selecting, ordering or excluding transactions. Front-running places an operation before a target; back-running follows it; a sandwich surrounds a user's operation to exploit state/price effects. These incentives make ordering a security boundary even without invalid execution. Contract-level protections and user constraints remain necessary; private submission changes exposure and service dependence, not the need to check execution outcomes. [MEV overview](https://ethereum.org/developers/docs/mev/)

Historical proof-of-work miners combined construction/proposal responsibilities differently. The Merge changed the consensus architecture, not the fundamental fact that execution order affects state. EIP-7732 proposes **enshrined** proposer-builder separation: new rules/roles inside the protocol rather than only external infrastructure. The consulted EIP header is Last Call and the Glamsterdam page reports testing with no mainnet date set, checked 2026-11-27. Do not describe that proposal as an already active replacement of all external relay systems. [EIP-7732](https://eips.ethereum.org/EIPS/eip-7732), [Glamsterdam](https://ethereum.org/roadmap/glamsterdam/)

## 9.2.3 — Guided read-only evidence investigation

Return to Module 01's [real block investigation](../module01-foundations/lesson03-blocks-and-finality.md). Use its [captured mainnet case](../module01-foundations/reference/mainnet-block-15537394.json) or an independently selected finalized mainnet case, without submitting any transaction. Preserve the checked date, endpoint or explorer/API source, and block hash. Follow one block across execution and consensus evidence:

| Question | Execution-side evidence | Additional source or limitation |
|---|---|---|
| Which transactions executed and in what order? | Block transaction list and transaction indices | Does not establish when each service first received them |
| How much gas was charged? | Receipt `gasUsed` and effective price; block gas totals/base fee | Block `gasUsed` is aggregate, not one user's fee |
| Which slot/proposer carried the payload? | Execution hash/number is the join key | Beacon block slot/proposer index comes from consensus API or corresponding explorer evidence |
| Is this the currently selected history? | Current queried block hash and receipt agreement | Endpoint trust remains; consensus source may supply canonical status |
| Is inclusion covered by finality? | Execution head/height alone is insufficient | Consensus finalized reference and verified ancestry/context, not merely a wall-clock wait |
| Which builder/relay produced it? | Usually not proven by ordinary execution fields | Independent relay evidence may be absent or incomplete; report unknown rather than infer from fee recipient |

The [Beacon API specification](https://ethereum.github.io/beacon-APIs/) describes beacon block/header and finality endpoints. Inspect the schemas for block `slot`, `proposer_index` and execution payload fields; identify which fields can join to an execution block. This is bounded specification reading, not a requirement to operate a consensus node. If the interactive documentation fails, use its [source repository](https://github.com/ethereum/beacon-APIs) and the `beacon/blocks`/header/state-finality endpoint definitions.

Write a source note separating observed field, your interpretation and unanswered provenance. If a free service rate-limits or blocks access, preserve the failure and use Module 01's captured case or the official schema for a method analysis, labeling live status unverified. Never present invented mainnet values as observations. This investigation teaches what an operator can and cannot diagnose from one interface.

## 9.2.4 — L2 execution adds another history and another operator

A rollup executes transactions in its own environment and uses L1 contracts/data facilities for settlement under its design. A sequencer can provide an early ordering/execution acknowledgement long before L1 settlement or withdrawal completion. **Optimistic** systems use a dispute mechanism against incorrect assertions; **validity** systems verify proofs of specified computation. Proof validity, data availability, timely inclusion and administrator trust are different properties.

A sequencer's role is not identical to an Ethereum validator's. Its ordering policy, outage recovery, forced-inclusion/escape mechanisms and upgrade permissions are network-specific. An L2 may be EVM compatible while differing in opcode support, gas accounting, L1 data charges, fee asset, time assumptions and finality signals. The total fee may include publication charges beyond `gasUsed × effectiveGasPrice`. A bridged token also has network/contract/bridge identity, not merely a familiar symbol.

**Data availability** concerns whether required data can be obtained to reconstruct/check results. Blobs and deployed PeerDAS improve L1's data-publication architecture; they do not provide permanent archival access or remove every L2 trust assumption. An external data-availability arrangement can introduce different parties and failure modes. Read the specific network's current official documentation instead of generalizing “secured by Ethereum” into a complete model. [Scaling overview](https://ethereum.org/developers/docs/scaling/), [EIP-7594](https://eips.ethereum.org/EIPS/eip-7594)

## 9.2.5 — Work through a bridge state machine

A **bridge message** coordinates an effect across environments. Source execution can create a message without causing immediate destination execution. The following generic sequence is a reasoning tool, not a universal API or timing rule:

```text
source transaction included
  -> required source evidence accepted by bridge policy
  -> message becomes eligible under proof/dispute rules
  -> destination transaction executes or explicitly fails
```

Suppose a fictional fixture records a source initiation at L2 block 30, a registration at L1 block 90, eligibility at L1 block 120, and no destination claim receipt. The source action succeeded and a message is eligible, but destination completion is unestablished. The user may still need to claim, a relayer may be delayed, or a destination execution could fail. Label these separately instead of showing one unconditional “sent” badge.

If the source block becomes noncanonical before acceptance, reconsider dependent claims under the bridge's rules. A cached source receipt must not advance the destination state on its own. If the message is retried, distinguish the same message ID from creating a second source operation, just as Module 01 distinguished a new sender nonce from retrying a read.

Before building cross-chain escrow, specify message identity/replay protection, destination authorization, partial failure, timeout and refund policy. Lab Escrow deliberately has one chain and no bridge; redeploying its bytecode on two chains does not create a cross-chain system. The additional complexity belongs in a separate advanced design.

## 9.2.6 — Operator questions and knowledge checks

Monitor whether endpoints agree about chain/deployment and head progression; whether a pending request is aging; whether receipts/status match intended application changes; and whether an indexer lags or has stale checkpoints. For actual validator operations also monitor peer/sync health, proposal/attestation duties and signer/slashing protection under the selected client's runbook. This course does not provide a production validator deployment guide.

A useful alert has a condition, evidence, impact and next read-only investigation, not only a red “Ethereum down” badge. For example, head advances but a checkpoint hash differs: freeze the projection's current label and investigate history before replay. A relay outage, execution-client sync problem, consensus-finality stall and L2 sequencer outage require different responses.

Explain which execution fields cannot identify a beacon proposer; why a valid block can still reflect adversarial ordering; which assumptions a relay adds; why L2 inclusion is not L1 settlement; and which stages remain after source bridge success. Complete the [exercise](exercises/lesson02/lesson02.md), then [transaction operations](lesson03-transaction-operations.md).
