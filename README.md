# Ethereum 0–100 — Course Edition 1

A course in modern Ethereum architecture, ecosystem literacy, execution, Solidity, and security-conscious engineering. Start by tracing how the system fits together, then work through local experiments and finish with Lab Escrow, a small native-ETH escrow with a Python event indexer.

## Course components

1. **Textbook.** Mental models, terminology, annotated examples, and engineering decisions.
2. **Lesson exercises.** Predict behavior, investigate it, then implement from written requirements.
3. **Module assessments.** Knowledge checks, independent practical assignments, and design reasoning, totaling 100 points each.
4. **Capstone.** Build up the skills for Lab Escrow in each module. Bring them together in Module 10.

## Start here

Begin with [Module 00 — Orientation](module00-orientation/README.md). Its four lessons need only a browser and text editor; they teach architecture, relevant history, specification/roadmap evidence, and contribution pathways. Complete its exercises and assessment before using [Local setup](setup.md) for Foundry installation on macOS/Linux or Windows through WSL, Python setup, and a local-node check. Then enter [Module 01 — Foundations](module01-foundations/README.md). Conceptual familiarity with Ethereum does not replace the cryptography, execution, consensus or tooling prerequisites taught in those lessons. The course assumes basic terminal familiarity: opening a terminal, changing directories, and running commands. If you are new to the terminal or Python, start with [Python 0–100](https://github.com/ajbeaver/Python0-100): its [setup guide](https://github.com/ajbeaver/Python0-100/blob/main/setup.md) introduces terminal use, and Modules 01–04 cover Python foundations, functions, collections, and imports. The later Ethereum modules use those Python skills alongside JSON and SQLite, covered in Python Module 08. You can study the Python material as needed; you do not need to finish that course before starting Ethereum. Read the lesson, predict before running commands, and keep your exercise implementation and written answers beside its specification. Start each submission from empty files.

Run transaction labs on loopback Anvil using its disposable accounts. Keep the RPC URL explicit in each command. Each lab states its required starting state. Starting a fresh Anvil process clears earlier deployments and local state. Save addresses and transaction hashes alongside observations that depend on them.

## Course textbook structure

| Module | Subject | Capstone checkpoint |
|---|---|---|
| 00 | [Orientation](module00-orientation/README.md) | Map the components and trust boundaries that Lab Escrow will connect; evaluate technical claims and contribution opportunities. |
| 01 | [Foundations](module01-foundations/README.md) | Describe the chain state that holds Lab Escrow’s ETH and identify the transactions that can change it. |
| 02 | [RPC and ABI](module02-rpc-and-abi/README.md) | Establish how the indexer reads chain evidence and how a client builds contract calls. |
| 03 | [Solidity Foundations](module03-solidity-foundations/README.md) | Represent deposits with typed records and explicit state transitions. |
| 04 | [Contract Interfaces](module04-contract-interfaces/README.md) | Design a payable escrow interface and the events its indexer will consume. |
| 05 | [Testing and Debugging](module05-testing-and-debugging/README.md) | Define the tests that will gate Lab Escrow’s release, refund, and withdrawal paths. |
| 06 | [Smart Contract Security](module06-smart-contract-security/README.md) | Write Lab Escrow’s threat model and prove that a callback or invalid caller cannot take someone else’s funds. |
| 07 | [Tokens and Composition](module07-tokens-and-composition/README.md) | Evaluate which design and accounting rules would change if Lab Escrow accepted tokens. |
| 08 | [Off-chain Indexing](module08-off-chain-indexing/README.md) | Build a replayable SQLite index keyed by chain, deployment, and canonical block evidence. |
| 09 | [Networks and Operations](module09-networks-and-operations/README.md) | Guard Lab Escrow tooling against the wrong chain, stale manifests, and ambiguous transaction state. |
| 10 | [Lab Escrow Capstone](module10-lab-escrow-capstone/README.md) | Deliver a tested local contract and a verifiable event projection with a clean-room demo. |

Keep assessed work in `assessment-answers.md` and separate source files named by the assignment. Mark an exercise complete once you can reproduce its evidence and explain your results.

## Independent study and contemporary scope

Read each textbook lesson before opening its independent exercise. Worked examples teach a method; your commands, observations and conclusions must come from your own task. Keep predictions visible, retain errors, and revisit the named prerequisite when a requirement feels unexplained. There are no arbitrary answer-length limits. Modules 00–01 include section-level prerequisite directions and explicit assessment criteria; later modules retain the existing engineering progression for subsequent instructional updates.

Contemporary claims have a date, network and evidence scope. The [Ethereum status register](docs/ethereum-status-register.md) distinguishes production capabilities, standards/practices, planned upgrades and research. The source packet in Module 00 provides fixed revisions and access-failure guidance. Proposal status alone does not prove activation, and a local simulation does not prove production consensus or security.

After the core, use the separate [post-foundation roadmap](docs/post-foundation-roadmap.md) to choose advanced development, infrastructure, security or research study with explicit prerequisite bridges. It is not an extra requirement for the escrow capstone. For the completed implementation's coverage and checks, see [Modules 00–01 validation](docs/modules00-01-validation.md).
