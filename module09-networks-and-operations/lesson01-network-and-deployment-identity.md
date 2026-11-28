# Lesson 9.1 — Verify the network, deployment and signing boundary

**Module:** [09 — Networks and Operations](README.md)

**Prerequisites:** Module 03's Counter deployment, Module 08's Python RPC/file handling, and Module 01's chain/block identity. A local Counter demonstration can be recreated from Lesson 3.1; no earlier exercise implementation is required. Use Python standard library and the course's pinned Foundry/Solidity/Cancun environment.

## Objectives and the operation we are protecting

Before constructing a write or importing history, establish which deployment you intend to use. Record build/creation/runtime evidence in a manifest, compare it with the current endpoint, and keep that identity record separate from signing credentials. Wrong-destination execution can be perfectly valid Ethereum execution and still be a serious operational failure.

## 9.1.1 — Four identities that look similar in a terminal

An **RPC URL** locates a service; a **chain ID** identifies a signing/replay domain; an **address** identifies an account in a chain; a **deployment** is a creation event and initialized program in a particular history. None alone establishes the others. A service can switch its backing node without changing URL, and two Anvil processes can deliberately share chain ID and deterministic accounts.

Chain-ID signing prevents some cross-network replay, not every wrong-chain mistake. If you authorize a new transaction on the wrong endpoint with that endpoint's valid chain ID, it can be accepted there. A chain ID is not an authentication certificate for the service answering your query. [EIP-155](https://eips.ethereum.org/EIPS/eip-155)

Likewise, a matching contract address and nonempty code are insufficient. The same creation address can recur in independent local runs using the same sender/nonce. Runtime bytes can match while constructor-initialized storage differs. Proxy addresses can retain their visible code while their implementation/administrative state changes. The capstone excludes upgradeability to keep this identity argument small, but a generic production manifest needs a policy for such dependencies.

## 9.1.2 — A manifest is data, not authority

A **deployment manifest** is a structured file connecting intended network, build and observed creation identity. Use JSON so another process can validate types and required fields. The capstone requires at least chain ID, contract address, creation transaction hash, creation block number/hash and runtime-code hash. Also retain compiler version, optimizer settings, EVM target, source revision/hash and constructor arguments for reproducibility.

Here is a schema illustration, not observed deployment evidence:

```json
{
  "chain_id": 31337,
  "contract_address": "0x<40 hex digits>",
  "creation_tx": "0x<64 hex digits>",
  "creation_block": 1,
  "creation_block_hash": "0x<64 hex digits>",
  "runtime_code_hash": "0x<64 hex digits>",
  "compiler": "0.8.30",
  "evm_target": "cancun",
  "constructor_arguments": ["<values from your deployment>"]
}
```

Placeholder strings are not valid values for a running checker. Store numeric positions consistently and reject missing fields, bad widths or unexpected types rather than substituting defaults. No key, mnemonic or wallet password belongs in this file. Manifest validation establishes intended identity, not authorization to sign as any account.

The compiler version controls source translation; the target EVM version controls which bytecode features/code-generation assumptions the compiler may use; the node's activated hardfork controls what execution accepts. These are separate axes. A Cancun target can be a deliberate compatibility baseline on a newer network; it is not a claim that the network has no later capabilities.

## 9.1.3 — Worked capture for a new Counter

Create the textbook Counter in an empty demo project and deploy it following Lesson 3.1. Set `COUNTER` to its address and `CREATE_TX` to the returned creation hash. Keep the actual constructor input and build configuration. Capture chain/creation/runtime evidence:

```bash
cast chain-id --rpc-url "$RPC_URL"
cast receipt --rpc-url "$RPC_URL" "$CREATE_TX"
CREATED=$(cast receipt --rpc-url "$RPC_URL" "$CREATE_TX" blockNumber)
cast block --rpc-url "$RPC_URL" "$CREATED" --field hash
CODE=$(cast code --rpc-url "$RPC_URL" --block "$CREATED" "$COUNTER")
cast keccak "$CODE"
cast call --rpc-url "$RPC_URL" --block "$CREATED" "$COUNTER" 'value()(uint256)'
forge --version
forge config
```

The receipt's contract address must match `COUNTER`, its status must be success, and its block hash must match the current block at `CREATED`. `CODE` must not be `0x`. `cast keccak` hashes these hex-encoded bytes using Ethereum Keccak; do not substitute Python's standardized SHA3-256. The getter checks initialization, which matching runtime code alone may not reveal. Forge's configuration describes the build, while observed runtime code describes the deployment.

A contract's build artifact can contain placeholders for immutable values or linked libraries. Comparing unresolved artifact bytes with observed code can report a false mismatch. For this lesson use simple Counter, hash observed runtime bytes and record exact initialization. Advanced library/immutable verification needs a documented resolution method rather than a blanket byte-string comparison.

## 9.1.4 — Validate before simulate, broadcast or import

A checker should first validate manifest structure, then obtain chain ID. Refuse a mismatch before any write. Obtain the saved creation receipt, verify its address/status/block identifiers and compare the current creation-block hash. Read runtime code at a selected current block and compare its Keccak with the manifest's expectation. If initializer state is part of expected identity, check its relevant record at the appropriate block too.

Distinguish three outcomes: **valid under these checks**, **mismatch/stale identity**, and **unavailable evidence**. An RPC outage is not permission to redeploy, an absent receipt is not an included failed creation, and a wrong code hash should not be silently replaced in the manifest with whatever the endpoint returned. That would erase the expectation the check was intended to enforce.

Python file handling can be simple:

```python
import json
from pathlib import Path

record = json.loads(Path("deployment.json").read_text(encoding="utf-8"))
if not isinstance(record.get("chain_id"), int) or isinstance(record["chain_id"], bool):
    raise ValueError("chain_id must be an integer")
if record["chain_id"] <= 0:
    raise ValueError("unsupported chain ID for this lab")
print(record["chain_id"])
```

The explicit Boolean rejection matters because Python treats `bool` as a subclass of `int`. This small structure check does not implement all deployment validation; your exercise combines it with the already-taught RPC and receipt methods. To invoke Cast from Python for Keccak, use `subprocess.run(["cast", "keccak", code], check=True, capture_output=True, text=True)`. A list of arguments avoids shell interpretation; `check=True` makes failure visible. Never build a shell command by concatenating untrusted addresses or endpoint strings.

## 9.1.5 — Negative experiments reveal whether the guard works

Run a second disposable node on port 8546 with chain ID 31338 and Cancun hardfork:

```bash
anvil --host 127.0.0.1 --port 8546 --chain-id 31338 --hardfork cancun
```

Point the read-only checker at `http://127.0.0.1:8546` using a command-line argument or documented configuration. It should reject the chain ID before any state-changing call. Then stop/restart only the original node with the original ID and no state loading. The familiar ID now passes, but creation/code evidence should fail because Counter is gone. A matching first account does not repair that identity.

Show that the checker sends no transaction: restrict its code path to read methods, record the node's block number/sender nonce before and after, and inspect its source/request transcript. Unchanged nonce alone is useful supporting evidence, not a complete proof about arbitrary hidden side effects. The design itself should keep checking read-only.

## 9.1.6 — Signing boundary and operational consequences

Only after identity is established should a transaction be prepared for an authorized signer. Simulation with `from=Alice` does not prove control of Alice. A manifest carrying Alice's address does not authorize a signature. The loopback node's unlocked account path is a deliberate lab convenience; a production signer may be hardware, an isolated service or a smart-account workflow with additional validation/delegation assumptions.

Keep the human's intended destination visible. A valid signature over the wrong contract is still valid authorization of the wrong contract. Protect against stale terminal variables by loading a manifest and checking it afresh rather than remembering an address from last week. The indexer and operator must use the same deployment record, or a correct dashboard could describe A while a write tool acts on B.

An RPC provider can lie about chain data, censor requests or lose access to history. These checks establish consistency with expectations through the endpoint, not absolute truth. Production verification may require independently operated sources, node operation or stronger proof systems; those are separate trust decisions, not properties gained by adding more JSON fields.

## Troubleshooting and knowledge checks

If code is empty, verify endpoint, address and selected block before assuming a compiler failure. If a creation receipt is absent after a restart, do not silently write a new creation hash into an old manifest. If code hashes differ, check compiler metadata, resolved immutable/library bytes and actual deployment before updating expectations. A checker that prints “ready” despite missing evidence is not a guard.

Explain how two nodes can share ID and address but differ in deployment; identify which fields cover build versus observed history; explain why a manifest cannot contain signing authority; and trace the different expected failures in the two-node/reset tests. Complete the [exercise](exercises/lesson01/lesson01.md), then [network architecture and settlement](lesson02-layer-2-and-bridge-semantics.md).
