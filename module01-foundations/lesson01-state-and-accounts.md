# Lesson 1.1 — State and accounts

**Course:** Ethereum 0–100, Edition 1\
**Module:** [01 — Foundations](README.md)\
**Study time:** Allow multiple sittings; understanding and reproducible evidence matter more than speed.

## Prerequisites

Complete [Module 00](../module00-orientation/README.md) and [Local setup](../setup.md), including version checks and a running loopback Anvil node. Be able to set shell variables and copy terminal output into a text file. No cryptography, Solidity, or deployment experience is assumed. All commands here are public reads; no private key is needed.

## Learning objectives

1. Explain what an Ethereum state transition changes.
2. Distinguish an account address from a private key and a wallet.
3. Inspect an account at a specific point in the chain.
4. Explain the direction of key and address derivation and the limits of account observations.
5. Separate endpoint, chain, block, and account identifiers in reproducible evidence.

## 1.1.1 — Build a model of state, history, and execution

Ethereum is a network for agreeing on an ordered history of transactions and the state they produce. A **transaction** is an authorized request for an operation, such as transferring ETH or invoking a contract. ETH is the network's native asset; its smallest unit is wei, with `10^18` wei in one ETH. A **node** is software that exposes and participates in a chain view. The course uses a local node so you can inspect the mechanics directly.

**State** is the information currently used to evaluate the next transaction. **History** records how the chain arrived there. If you inspect Alice's balance, you learn one value at the selected block. You have not yet learned every transfer or fee that produced it. Several different histories can lead to the same final balance.

A smart contract is a program whose deployed code and persistent data are associated with an account. The Ethereum Virtual Machine (EVM) executes that code. Ordinary contract execution happens when a transaction or another call reaches it; deploying a contract does not start an independent background process. A deadline in storage will not trigger itself when the clock passes it. Someone must submit a transaction that checks the deadline and changes state.

The word **decentralized** describes how a network's participants validate and agree on history. It does not remove the need to specify what a program does. In these labs Anvil is one local node providing an execution environment, so you can inspect the mechanics before studying distributed agreement.

## 1.1.2 — State before and after execution

Think of a block as a batch of transactions executed in a definite order. Starting with the parent block’s resulting state, execution applies each transaction in sequence. An ETH transfer changes the sender’s and recipient’s balances. It also consumes a sender nonce and charges an execution fee. A smart contract call can additionally change persistent storage.

An account can have a balance, nonce, code, and storage. **Balance** counts native ETH in wei. For a plain sender, the **nonce** counts transactions sent and orders its next transaction; Lesson 1.2 develops this mechanism. **Code** means the executable bytes (bytecode) associated with the account. **Storage** is persistent contract data, retained between executions, such as deposit records. A **fee** pays for execution resources, rather than transferring value to the intended recipient. In this course, an externally owned account (EOA) is a plain key-controlled account used to authorize transactions. A conventional contract account has deployed code that executes when called. Production Ethereum also supports EIP-7702 code delegation for EOAs, and contract wallets can authorize actions through program logic. Therefore, having an EOA key does not universally imply empty code. The local labs use plain undelegated accounts; they do not teach delegation signing yet. See [programmable-account context](../module00-orientation/lesson02-architectural-turning-points.md).

## 1.1.3 — Keys, addresses, wallets, and signing

For a conventional key-controlled account, the relationship is:

```text
private key → public key → Ethereum address
    secret       public       public
```

One byte contains eight bits and is displayed using two hexadecimal digits. A private key is a secret 256-bit number chosen from the valid range of the **secp256k1 elliptic curve**, the mathematical system used for these signatures. A public key is computed from it using elliptic-curve multiplication. A **digital signature** is evidence that the signing key authorized particular data; it does not encrypt that data. Verification checks that authorization without requiring the verifier to know the secret. A transaction signature authorizes a transaction, not every future request from that address.

For an ordinary EOA, hash the 64-byte public-key coordinates with **Keccak-256**, then take the last 20 bytes as the address. A hash maps input bytes to a fixed-size digest. Keccak-256 and standardized SHA3-256 are different functions; substituting one changes the result. You do not need to implement either cryptographic operation for this lesson.

The forward computations are practical. Recovering a suitably generated private key from a public key is computationally infeasible with current practical methods; searching for a key matching a particular address is also infeasible. This is a security assumption about computational difficulty, not a claim that addresses contain reversible encrypted keys. A balance and runtime code are state values, not additional secret-key encodings. Some transaction signatures permit recovery of the public key; that still does not reveal the private key.

This reasoning assumes a well-generated, uncompromised secret. Anvil keys are deliberately public and deterministic: its startup output supplies them from a known development configuration. Finding an Anvil key in that output is not deriving it from an address. Never use these accounts for real funds. Do not include keys or seed phrases in lab evidence.

A wallet is software or hardware that manages credentials and helps construct and sign requests. The account is the chain object; the wallet is a tool for using it. The RPC endpoint is the service answering your queries. None of these terms is interchangeable.

### Check your understanding

A colleague recognizes an Anvil address and looks up its documented development key. Which source supplied the secret? Would the same procedure work for an arbitrary securely generated account? Explain the difference before continuing.

## 1.1.4 — Read an address in context

An address is a 20-byte identifier, commonly displayed as 40 hexadecimal digits prefixed by `0x`. A wallet helps manage signing credentials and construct requests. The private key authorizes signatures. Anyone with RPC access can inspect a public address, even if they cannot sign as that account.

When Anvil starts, it supplies funded accounts for development. Compare a funded account and an unused address after completing [local setup](../setup.md):

```bash
cast balance --rpc-url "$RPC_URL" "$ALICE"
cast code --rpc-url "$RPC_URL" "$ALICE"
cast balance --rpc-url "$RPC_URL" 0x000000000000000000000000000000000000bEEF
```

On a fresh course chain, the first balance is positive, Alice’s code is `0x`, and the unused balance is zero. Empty code alone cannot distinguish a plain EOA from an unused address. Record the chain ID and block height with measurements. Two networks can use the same address string with different histories and balances.

## 1.1.5 — Interpret an account observation

The three Cast commands ask the node questions; they do not send an ETH transfer. `--rpc-url` chooses the endpoint, and the final address identifies the account being inspected. The empty byte result from `cast code` is different from a numerical balance of zero.

| Observation | What it establishes | What it leaves unknown |
|---|---|---|
| Positive balance | The address holds native ETH at the queried state | Who controls it or why it was funded |
| Empty code | There is no ordinary runtime bytecode there at that state | Whether someone owns a corresponding private key |
| An address string | A possible account identifier | Its balance or role on a different chain |

The public queries above require no signing authority. Anvil deliberately supplies known local keys for testing; that development convenience must not be confused with what an RPC account inspection reveals.

For Lab Escrow, an account balance answers “how much ETH is here?” Storage answers “which obligations does the program recognize?” Keep those questions separate from the first lesson onward.

## 1.1.6 — Work through a fixed-block observation

An address does not encode its chain ID or block height. The **chain ID** is a configured network identifier, also used in transaction replay protection. A **block number** is a position in that chain's history. A **block hash** identifies a particular block at that position. The **RPC URL** locates an endpoint, which can later serve a different node or chain. Even chain ID plus address is not proof of a unique local run: a restart can reuse both.

Use a fresh idle node from setup. In Terminal B, inspect the third prefunded account as a worked example, leaving Alice and Bob for your exercise. Copy the third address from Anvil into `SAMPLE`; never copy its key.

```bash
export RPC_URL=http://127.0.0.1:8545
SAMPLE='PASTE_THIRD_ADDRESS'
cast --version
cast chain-id --rpc-url "$RPC_URL"
HEIGHT=$(cast block-number --rpc-url "$RPC_URL")
printf '%s\n' "$HEIGHT"
cast block --rpc-url "$RPC_URL" "$HEIGHT" --field hash
cast balance --rpc-url "$RPC_URL" --block "$HEIGHT" "$SAMPLE"
cast code --rpc-url "$RPC_URL" --block "$HEIGHT" "$SAMPLE"
```

`$(...)` captures command output into a shell variable; it does not store the chain itself. `printf` displays the captured height. In the final two commands, `--block` selects the state after that numbered block, rather than allowing each query to choose a moving `latest`. Both commands use the same endpoint, height, and account. `cast block` retrieves the block record, and `--field hash` selects its hash. No transaction is submitted by any of these commands.

With the default fresh Anvil configuration, expect this shape of output, in command order (the version and hash depend on your installation and run):

```text
cast Version: ...
<additional version/build lines may appear>
31337
0
0x<64 hexadecimal digits from this run>
10000000000000000000000
0x
```

The balance is 10,000 ETH expressed as integer wei, not 10,000 wei. The final `0x` is an empty byte sequence, not the integer zero. The positive balance and empty code show that funding does not require deployed runtime code. These outputs do not prove how the account was funded; here the startup configuration supplies that context. A nonzero height or different balance means your starting state differs: investigate or restart before calling it a fresh-node observation.

Copy actual outputs into your notes. Do not copy the illustrative hash placeholder. A table can summarize observations, but keep the commands and their outputs so someone can audit the summary. A TSV file is plain text with literal tab characters separating fields, one header and one row per observation. This is a schema, not a completed exercise row:

```text
chain_id<TAB>block_number<TAB>address<TAB>balance_wei<TAB>code
```

Replace `<TAB>` with actual tabs in your editor. Store the RPC URL, block hash, tool versions, and the fact that this was a fresh run in accompanying notes. Those describe the observation context; they are not values extracted from the account address.

### Why an apparently unused address reads as zero

For an address absent from the state, balance queries return zero and code queries return empty bytes. That lets clients inspect arbitrary addresses without first creating accounts. An existing account can also have zero balance and empty code. Neither result proves absence from state, absence of a corresponding private key, or absence of historical activity. In this lab, “unused” means we have not deliberately used it in this fresh run. It is not a cryptographic classification.

### Troubleshooting and evidence limits

- A connection error is not a zero balance. Check that Anvil is running and that the endpoint matches setup.
- An invalid-address error usually means a placeholder or incomplete address was copied. Use the full `0x` plus 40 hexadecimal digits.
- A missing block after restart means the selected state may no longer exist. Do not silently replace its height with `latest` and label the output as the original observation.
- A fixed height makes reads consistent on this quiet lab chain. It does not prevent reorganization on a live chain. Record the block hash and recheck it if history may have changed; Lesson 1.3 develops this distinction.
- Public reads establish what the endpoint reports. They do not establish that a remote endpoint is honest or that the block is final.

Use `cast balance --help`, `cast code --help`, and `cast block --help` to inspect your installed command syntax if it differs. Keep any error and the correction in your notes.

## 1.1.7 — Preview: locating a deployment

**Deployment** creates a contract account with runtime code and initial storage through transaction execution. Its **contract address** identifies where that program is found on a particular chain. It is distinct from the deployer's address and from the **transaction hash**, which identifies the transaction. A **receipt** is the execution record associated with an included transaction; for ordinary top-level contract creation it includes the created contract address, execution status, and inclusion block identifiers. Module 03 teaches deployment; you will not deploy anything here. Contract addresses are produced by creation rules, not by assigning the contract an EOA signing key.

A deployment record (often called a manifest) helps another person locate and verify a deployment. A useful record associates its network context, contract address, creation transaction, and inclusion block evidence. A label such as “local escrow” is convenient for humans but is insufficient to retrieve code. On a reset local node even an old chain ID and address can look plausible while the old deployment is gone. Verification therefore needs current observations as well as saved identifiers. Module 09 develops operational identity checks.

The exercise asks you to design an account-observation handoff. This uses things you can already inspect, while reserving deployment-specific evidence collection for the deployment lessons.

## 1.1.8 — Lab Escrow connection

Lab Escrow will have a contract address and will hold ETH at that address. Its storage will track who has a claim on each deposit. The account balance provides a total for the address. It cannot identify the rightful recipient of any individual deposit.

## Knowledge checks

Before opening the exercise, explain these without running commands. Revisit the indicated sections if you cannot justify an answer; recognizing a term is not enough.

1. Which forward steps connect a private key to an ordinary EOA address? What assumption makes the reverse direction impractical? (§1.1.3)
2. Which command selects a network endpoint, which retrieves the chain ID, and which option fixes the state for an account query? (§1.1.6)
3. What do zero balance and empty code establish, and which ownership or history claims remain unsupported? (§1.1.5–1.1.6)
4. Why could an address and chain ID from yesterday be insufficient after restarting Anvil? (§1.1.6–1.1.7)

Explain why a contract does not refund itself merely because its stored deadline passed. What would you need beyond a balance read to identify a deposit's rightful recipient?

## Practice

Work through the [exercise specification](exercises/lesson01/lesson01.md). After reviewing your work, continue to [Lesson 1.2 — Transactions and gas](lesson02-transactions-and-gas.md), or return to the [module index](README.md).

## Further reading

- [Ethereum accounts](https://ethereum.org/developers/docs/accounts/): keys, address derivation, and account fields.
- [Cast balance reference](https://getfoundry.sh/cast/reference/balance/), [code reference](https://getfoundry.sh/cast/reference/code/), and [block reference](https://getfoundry.sh/cast/reference/block/): command options. These are reference lookups, not prerequisites to infer undocumented commands.
