# Module 02 — Final Assessment

**Scope:** Lessons 2.1–2.3\
**Total:** 100 points

Prerequisites: complete all three lessons and exercises. Use a fresh disposable local node for each practical comparison, explicit RPC URL and block identities. ABI-only encoding can be done offline. No contract implementation is assumed. Record predictions before experiments. Keep written reasoning in `assessment-answers.md`; save each assignment's source/configuration/evidence in its specified location. No answer-length or study-time limit applies.

## Part A — Knowledge assessment (30 points)

Choose one answer per question and justify it. Each is worth 3 points: 1 for the correct option and 2 for a mechanism/evidence explanation. A bare option earns at most 1. The section pointers in the coverage report identify remediation; no answer key is provided.

**1.** Which field correlates a JSON-RPC response to its request?

A. `method`\
B. `id`\
C. `params`\
D. `gas`

**2.** Which is empty RPC byte data?

A. `"0x0"`\
B. `"0x"`\
C. `"0x00"`\
D. `null`

**3.** Which case can be a successful RPC response?

A. TCP connection refused\
B. Invalid JSON body\
C. A receipt lookup returning `null`\
D. A response with only an `error` object

**4.** What does `eth_call` persist?

A. All writes\
B. ETH transfers only\
C. Logs only\
D. No chain state changes

**5.** What can change between a successful preflight and inclusion?

A. The target contract’s storage\
B. The number of bytes in an address\
C. The transaction’s signed calldata\
D. The integer definition of wei

**6.** What happens to a sender nonce after a simulation?

A. It increments\
B. It decrements\
C. It stays unchanged\
D. It becomes the block number

**7.** What determines the ordinary function selector?

A. Keccak-256 prefix of the canonical signature\
B. Sender nonce\
C. Hash of the first argument\
D. ABI return type

**8.** How many bytes encode one static uint256 argument?

A. 4\
B. 20\
C. 32\
D. 256

**9.** What does the head word for a top-level string argument contain?

A. Its first 32 characters in all cases\
B. The target address\
C. An offset into the argument encoding\
D. The transaction hash

**10.** Which field selects the contract that receives calldata?

A. `to`\
B. `nonce`\
C. `gasUsed`\
D. `effectiveGasPrice`

## Part B — Independent practice (50 points)

### Assignment 1 — JSON-RPC requests (10 points)

Create `pinned-reads.md` with raw balance requests for Alice and Bob before and after a 23-wei transfer at two explicitly pinned heights. Requery the earlier height after the send, retain each height/hash and decode quantities as integers. Explain what changed and why the old observation remains meaningful. Keep endpoint, chain ID, commands, responses and the real transfer receipt. Prerequisites: §2.1.1–5 and Module 01 transfer method. Success requires coherent two-party state snapshots, not four unrelated latest reads.

### Assignment 2 — Calls and simulation (15 points)

Create `call-audit.md` comparing simulated transfers of 11 and 29 wei from Bob to Alice, then one actual 11-wei transfer. Hold other inputs constant and retain starting/ending balances, nonces, heights, simulation return data, estimate result and real receipt. Verify which operation changed state; reconcile sender fee separately from value. Explain one ordering/context risk that a preflight cannot eliminate. Prerequisites: §2.2.1–5 and Module 01 fee equations.

### Assignment 3 — ABI and calldata (25 points)

Create `abi-audit.md` with encodings for `grant(address,uint256)` and `grant(address,bytes)` using Alice's public address, integer 4096 and raw bytes `0x1234`. Annotate selector, every head/tail word, byte offsets, lengths and padding. Decode independently and account for full payload lengths; encoder output alone is insufficient. Explain why the address argument differs from the transaction destination. Prerequisites: §2.3.1–4, including the explicit dynamic-bytes rule. No universal ABI decoder is requested.

## Part C — Design reasoning (20 points)

Answer in your own words. Each question is worth 10 points.

1. How would you prove two separately queried balances refer to the same observed chain state?
2. Why would a service require a real receipt before marking an escrow as funded after simulation?

Prerequisite check: C1 applies §2.1.4/6 (fixed state, hash recheck and provider limits); C2 applies §2.2.1/3/5 (discarded effects, context changes, receipt and application evidence).

## Grading

| Component | Points |
|---|---:|
| Knowledge assessment | 30 |
| Assignment 1 | 10 |
| Assignment 2 | 15 |
| Assignment 3 | 25 |
| Design reasoning | 20 |
| **Total** | **100** |

For each practical assignment, retain the course weighting: 60% for satisfying the explicitly listed behavior requirements, 30% for reproducible source/commands/starting-state and observed evidence, 10% for clear interpretation and limitations. Award partial credit per demonstrated behavior; a claimed observation without supporting output does not earn evidence credit. For each design answer, award 6 points for the correct mechanism and 4 for applying it to the scenario. Totals remain 30 knowledge + 50 practice + 20 design = 100. Correct unsafe category errors before proceeding, even when the numeric score passes.

**90–100:** Mastered\
**75–89:** Passed, with targeted review\
**Below 75:** Repeat the relevant lessons and reassess

**Status:** Not submitted
