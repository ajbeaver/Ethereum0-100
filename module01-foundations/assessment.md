# Module 01 — Final assessment

**Scope:** Lessons 1.1–1.3 and their independent exercises\
**Total:** 100 points. Open textbook and your own evidence; no completed solution files are provided.

Complete all three exercises first. Keep reasoning in `assessment-answers.md` beside this specification, with the practical artifacts named below. Record predictions before executing. Use disposable loopback Anvil; no Solidity or public funds are required. There is no word limit. State units, assumptions, endpoint, network, run and block context for observations. Preserve errors rather than inventing results.

## A — Explain the mechanisms (30 points)

Answer each question with a claim and a reason. Each is worth 3 points: 1 for the correct distinction and 2 for explaining the mechanism/evidence limit. A bare vocabulary answer earns at most 1 point.

1. How does a private key relate to a public key and an ordinary EOA address? Why doesn't querying balance reveal the private key? (§1.1.3)
2. What do zero balance and empty code establish, and which key-ownership/history conclusions do they leave unsupported? (§1.1.4–6)
3. Why are chain ID and block number observation metadata rather than values decoded from an address? (§1.1.6)
4. Distinguish ETH value, gas limit, gas used, fee caps and actual execution fee. Which values let you compute the fee actually charged? (§1.2.1–3)
5. What survives an included execution failure, and what is rolled back? Contrast rejection before inclusion. (§1.2.5)
6. Why doesn't a missing receipt mean status 0 or prove that a retry is safe? (§1.2.5–6)
7. What do a block number, block hash and parent hash each identify? (§1.3.1,3–4)
8. What can agreement between a receipt hash and the current queried block hash establish? What does it not establish? (§1.3.3)
9. How do execution clients, consensus clients and validators contribute differently? (§1.3.2; Module 00 architecture)
10. Why are descendant depth and PoS finality different, and why can't Anvil's usual immediate blocks demonstrate mainnet finality? (§1.3.2,5)

## B — Independent practical evidence (50 points)

### B1 — New account snapshot (10 points)

Create `account-snapshot.md` on a fresh idle node for Alice and the fourth and fifth prefunded Anvil addresses (counting Alice as first). These latter two addresses were not required in Exercise 1.1. Record how you selected them, endpoint/chain ID, exact common height/hash, integer balances and code, plus commands/output. Explain supported conclusions and limits. Do not record private keys. Use §1.1.6's fixed-block method; an account's code/balance alone need not prove its role.

Grading: 4 points for correct three-address snapshot with a common block, 3 for reproducible commands/context, 3 for defensible interpretation and absence of ownership/history overclaims.

### B2 — Compare two transfer values (15 points)

Start fresh. Create `fee-reconciliation.md` comparing 0.01 and 0.02 ETH transfers between distinct plain Anvil accounts. Keep the node quiet and neither party as fee recipient. For each transfer record fixed before/after balance states, sender nonce, transaction and receipt, including actual price and block identity. Verify both signed balance equations and explain why value doubling does not by itself double gas. Different actual prices must be handled using each receipt, not hidden by using a common estimate.

Prerequisites: §1.2.2–4,7. No implementation is required.

Grading: 5 points for correctly scoped transaction/receipt/state evidence (partial credit per transfer), 6 for integer fee and both-party reconciliation (3 per transfer), 4 for value/work/price reasoning and stated assumptions.

### B3 — Three-block history and reset (25 points)

Start another fresh quiet automining run. Create `history-audit.md` for three successive transfers with distinct small positive amounts you choose. State choices and predict block/nonce progression before sending. Capture each transaction hash, receipt and corresponding full block, verifying receipt/block identity, transaction membership and the two parent links between those three blocks.

Restart only the local node. Before new sends, retain successful chain/height queries and raw receipt lookups for all three old hashes. Explain what a cached first-run record would misrepresent, why missing is not failed execution, and why this is not a production finality experiment. Do not require changed genesis hash as proof of reset.

Prerequisites: §1.3.3–4,6–7 and Lesson 1.2 transfer method.

Grading: 5 points for predictions and reproducible run context; 6 for three complete inclusion records (2 each); 4 for two justified parent links (2 each); 5 for isolated reset and captured missing evidence; 5 for correct interpretation and limits. If blocks are unexpectedly nonconsecutive, retain/correct the experiment as taught rather than claiming unobserved links.

## C — Applied design reasoning (20 points)

1. A vault's public ETH balance equals 18 wei. Why is that insufficient to decide which depositor may withdraw which amount? Explain the difference between assets and recorded obligations without inventing a Solidity layout. (10 points: 4 for the balance/storage distinction, 4 for a concrete ownership ambiguity, 2 for identifying needed application evidence.) Prerequisites: §1.1.5,8.
2. A payment request times out, later has a successful receipt, and the UI wants to trigger irreversible offchain delivery. Propose evidence-based labels and checks across those stages. Address duplicate requests, current canonical inclusion, settlement policy and what cannot be established by this local course lab. (10 points: 3 for uncertainty/nonce reasoning, 3 for receipt/application-result distinction, 4 for canonicality/finality policy and simulator limits.) Prerequisites: §1.2.5–6 and §1.3.2–6.

## Grading and remediation

Sum A (30), B1 (10), B2 (15), B3 (25) and C (20). Award points for observable evidence and justified reasoning, not output volume. **90–100:** mastered; **75–89:** passed with targeted review; **below 75:** repeat the affected observations and revise. Keep the original predictions visible when correcting misunderstandings.

Regardless of total, correct these before moving on: leaking a real signing secret, treating missing evidence as failure, replacing actual receipt price with a fee cap, or claiming Anvil proves mainnet finality. Do not submit real credentials as evidence. A failed command handled with correct diagnosis can earn interpretation credit, but cannot substitute for the required successful local practical observation.

Proceed to [Module 02 — RPC and ABI](../module02-rpc-and-abi/README.md) when you can reproduce the practical evidence and explain its limits.
