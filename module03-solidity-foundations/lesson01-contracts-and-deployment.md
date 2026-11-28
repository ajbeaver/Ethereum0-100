# Lesson 3.1 — From Solidity source to a deployed account

**Module:** [03 — Solidity Foundations](README.md)\
**Prerequisites:** Modules 01–02, Foundry and a fresh loopback Anvil using the course setup. Set `RPC_URL` and `ALICE`. You can inspect code, send transactions and distinguish simulation from persistence; no previous Solidity syntax is assumed.

## Outcomes

Read a small contract as a program, create a reproducible project, distinguish source/ABI/creation/runtime/storage, deploy an initialized instance, and retain enough evidence to distinguish it from another deployment.

## 3.1.1 — Start with the artifacts, not a magic address

A Solidity source file describes contract types. The compiler checks types and produces artifacts: an ABI, creation bytecode, runtime bytecode and metadata. The ABI is a client description, not executable code. **Creation code** runs when a new contract is created; it initializes storage and returns the **runtime code** installed at the new account. Later calls execute that runtime against the instance's own storage.

The deployment address is where the instance lives on a particular chain. It is neither the source file's identity nor the deployment transaction hash. Several instances can share runtime code while retaining independent state. Editing or recompiling a local source file does not replace already-deployed code.

## 3.1.2 — Create a clean demonstration project

Keep the textbook demonstration separate from independent exercise projects. From the course root:

```bash
cd module03-solidity-foundations/exercises/lesson01
mkdir counter-demo
cd counter-demo
mkdir -p src test
cat > foundry.toml <<'TOML'
[profile.default]
src = "src"
test = "test"
solc = "0.8.30"
evm_version = "cancun"
TOML
```

If `counter-demo` exists, inspect it or choose a new name rather than overwriting work. The directory containing `foundry.toml` is the **project root**; run Forge there. `src` holds source, `test` will hold tests, `out` later holds compiler artifacts and `cache` holds generated build state. No library installation is needed for this example. Forge may download the pinned compiler on first use, which needs internet access.

Write the following complete demonstration in `src/Counter.sol`. It is an illustrative Counter, not the Meter implementation assigned in the exercise.

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;

contract Counter {
    uint256 public value;

    constructor(uint256 initialValue) {
        value = initialValue;
    }

    function increment() external {
        value += 1;
    }
}
```

## 3.1.3 — Read syntax and meaning together

`//` starts a comment. SPDX names the source license; it does not certify security. `pragma solidity 0.8.30;` constrains the compiler version accepted by this source. Braces group the contract and function bodies; semicolons terminate declarations and statements. Solidity names are case sensitive.

`contract Counter` defines a type. `uint256` is an unsigned integer from zero to `2^256 − 1`, not a decimal ETH amount. The state variable `value` is declared outside functions and persists in this address's storage. `public` generates a getter `value()`; it does not allow arbitrary external assignment. `constructor` runs once during creation. Its parameter is an initialization input, not an automatically persisted second variable.

`function increment() external` exposes an ordinary method taking no arguments and returning no value. `+= 1` reads and updates persistent state. Solidity 0.8 ordinary arithmetic checks overflow; reaching the maximum and adding one reverts rather than wrapping. A committed update therefore needs successful transaction execution. A simulated call can execute the body but discard the change.

There is no signing private key assigned to Counter. A conventional contract account follows its runtime logic when invoked. The external account authorizes transactions reaching it; the code determines which operations are permitted. This Counter intentionally permits anyone to increment because it teaches persistence, not ownership policy.

## 3.1.4 — Three version choices that must not be confused

The **compiler version** selects Solidity parsing, type checking and code generation. The **EVM target** tells the compiler which instruction semantics/features it may emit for. The **node hardfork configuration** selects the execution rules actually supported by the environment. They are related but independent. `solc = "0.8.30"` with `evm_version = "cancun"` does not make the node activate every production feature available after Cancun.

The course deliberately targets a reproducible Cancun execution baseline while teaching modern production context separately. Compiling for a newer target than the destination supports can produce invalid-opcode failures. Changing optimization or metadata settings can change bytecode too. Record `forge --version`, `anvil --version`, compiler and target with evidence. Do not solve a compatibility problem by silently dropping the pins.

## 3.1.5 — Build, deploy and interpret the outputs

From the project root, with Anvil running:

```bash
forge build
forge inspect src/Counter.sol:Counter abi
forge inspect src/Counter.sol:Counter bytecode
forge inspect src/Counter.sol:Counter deployedBytecode
forge create --rpc-url "$RPC_URL" --from "$ALICE" --unlocked --broadcast \
  src/Counter.sol:Counter --constructor-args 7
```

`forge build` invokes the configured compiler. A successful build means the source passed compilation, not that the logic meets an application requirement. `forge inspect` reads build artifacts. `bytecode` is creation code; `deployedBytecode` is the runtime template. An ABI listing includes constructor and function schemas, not state values from the chain.

`src/Counter.sol:Counter` names file and contract type. `--constructor-args 7` initializes this deployment. `--from` and `--unlocked` use your disposable local account. `--broadcast` actually submits rather than leaving the create operation as a dry run. A typical successful output identifies a deployer, a deployed address and a transaction hash. Copy your actual address and hash:

```bash
COUNTER='PASTE_DEPLOYED_ADDRESS'
CREATION_TX='PASTE_DEPLOYMENT_TRANSACTION_HASH'
cast chain-id --rpc-url "$RPC_URL"
cast receipt --rpc-url "$RPC_URL" "$CREATION_TX"
cast code --rpc-url "$RPC_URL" "$COUNTER"
cast call --rpc-url "$RPC_URL" "$COUNTER" 'value()(uint256)'
cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked "$COUNTER" 'increment()'
cast call --rpc-url "$RPC_URL" "$COUNTER" 'value()(uint256)'
```

Expect nonempty runtime code, a successful creation receipt with contract address, a getter result of 7, then a successful increment receipt and getter result 8. The bytes printed by `cast code` are runtime code, not the constructor or Solidity source. For this simple storage-initialized contract, two instances with different initial values can have matching runtime bytes. Later `immutable` values can be embedded in runtime code, so do not generalize that equality to every contract.

The getter's `'value()(uint256)'` syntax gives both the no-argument call and return decoding schema. The increment command has no return schema because a transaction returns execution evidence, not an ordinary Solidity return value to your terminal.

## 3.1.6 — Record enough to repeat and distinguish

Retain source revision, configuration, tool versions, constructor inputs, endpoint, chain ID, deployer, contract address, creation transaction and receipt block number/hash. Record a runtime-code observation or hash when comparing deployments. The address says where; creation evidence says how this instance appeared; source/build settings say what was intended to be created. A local reset can invalidate all saved chain evidence while retaining familiar addresses and chain ID.

To reason about independent instances, imagine deploying initial values 7 and 12, then incrementing only the first. Their stored values become 8 and 12 even though they came from one artifact. The state belongs to each address. This is the mechanism your exercise changes, not a completed answer for its new Meter methods.

## Checks, failure diagnosis and ecosystem connection

Explain which artifact initializes state and which executes later calls. Explain why public storage does not mean externally assignable storage. Predict what recompiling does to an existing address. Distinguish compiler version, EVM target and destination capability.

For a compile error, read file/line and fix syntax before attempting deployment. For a missing `foundry.toml`, return to the project root. For a getter returning empty bytes, inspect chain identity and `cast code` before decoding. For a deploy command reporting simulation only, check `--broadcast`. For an included failure, inspect the actual receipt rather than assuming a command error describes inclusion.

Wallets, explorers and deployment tools all depend on the relationship among verified source, ABI, code and network identity. A verified source page helps reproduce code but is not an audit of its application logic. Use the [Solidity 0.8.30 contract documentation](https://docs.soliditylang.org/en/v0.8.30/contracts.html) and [Foundry create reference](https://www.getfoundry.sh/reference/forge/create) for versioned semantics and installed syntax. Sources checked 2026-11-27.

**Next:** [Exercise 3.1](exercises/lesson01/lesson01.md), then [Types and storage](lesson02-types-and-storage.md).
