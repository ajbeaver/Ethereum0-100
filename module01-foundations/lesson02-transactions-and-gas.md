# Lesson 1.2 — Transactions, gas and uncertain outcomes

**Module:** [01 — Foundations](README.md)\
**Prerequisites:** Complete [Lesson 1.1](lesson01-state-and-accounts.md) and [setup](../setup.md). You can select an endpoint, inspect balances at a height, and distinguish address, key and wallet. No Solidity, contract deployment or transaction-format implementation is assumed.

## Learning objectives

Trace an authorized request from submission to receipt, interpret transaction and receipt fields, calculate balance changes in integer wei, and distinguish rejection, included failure and missing evidence. Reason about retries using sender nonces without assuming that a new transaction is the same business operation.

## 1.2.1 — What a transaction requests

An ordinary transaction specifies a destination (`to`), ETH `value`, input bytes (`input`, also called **calldata**), a sender **nonce**, gas terms and authorization. Empty calldata means no application bytes were supplied; it does not mean the transaction has no fields. To a plain account with no executable code, an ordinary ETH transfer needs no function arguments. A contract can interpret calldata as instructions, which Module 02 teaches.

The signature authorizes transaction fields under a signing scheme and network context. An **unlocked account** is an account the node is permitted to use for sending. Our loopback Anvil has publicly known disposable accounts; `--unlocked --from` asks that node to authorize a send. It is not a technique for sending from arbitrary public addresses and is not a production custody recommendation.

A **transaction hash** identifies the signed transaction. A **pending pool** stores transactions not yet included. Submission and network propagation precede inclusion in a block. Execution then produces an outcome, recorded in a **receipt**. A transaction may be rejected before admission, delayed, replaced, included successfully, or included with failed execution. Seeing a hash does not establish which outcome occurred. [Transaction overview](https://ethereum.org/developers/docs/transactions/)

Separate three questions: did the service accept the request, does the current history include it, and did it produce the intended application result? Even a successful EVM execution can implement a bad application rule. The last question eventually requires application state and events, not only a green receipt status.

## 1.2.2 — Value, gas and price have different units

**Value** is native ETH requested for transfer. **Gas** measures execution resources under protocol rules. A **gas limit** is the maximum gas the transaction authorizes for execution. **Gas used** is the charged amount reported for the included execution, after applicable accounting rules. **Gas price** is wei per gas. One ETH is `10^18` wei; one gwei is `10^9` wei. Gas is not an amount of ETH until multiplied by a price.

For an ordinary type-2 transaction, `maxFeePerGas` caps the total price per gas and `maxPriorityFeePerGas` caps the tip. The block's **base fee** is burned on Ethereum L1; the priority portion goes to the block's fee recipient. For an eligible transaction:

```text
effective price = min(maxFeePerGas, baseFeePerGas + maxPriorityFeePerGas)
execution fee in wei = gasUsed × effectiveGasPrice
```

A fee cap below the base fee does not force a cheap execution; it prevents inclusion at that base fee. The caps express willingness to pay, while the receipt reports the price charged. [EIP-1559](https://eips.ethereum.org/EIPS/eip-1559)

A plain transfer to an existing plain EOA with empty calldata and no extra transaction features uses 21,000 gas. More complicated inputs, account behavior or transaction features can change this. Doubling the value alone does not double the instruction workload. A gas limit of 50,000 is not a promise to spend all 50,000 gas. Conversely, a failed execution is not automatically free. [Gas and fees](https://ethereum.org/developers/docs/gas/)

The formula above describes execution fees in this bounded local transfer. Blob transactions and rollup fee components have additional rules. Do not apply a local execution-fee formula as a universal all-network invoice.

## 1.2.3 — Worked arithmetic with signed deltas

Define a balance delta as `after − before`. An increase is positive; a decrease is negative. Suppose a successful transfer sends 0.003 ETH and the receipt reports 21,000 gas at 2 gwei per gas. Convert units before multiplying:

```text
value = 3,000,000,000,000,000 wei
price = 2,000,000,000 wei/gas
fee = 21,000 × 2,000,000,000 = 42,000,000,000,000 wei
sender delta = −(value + fee) = −3,042,000,000,000,000 wei
recipient delta = +value = +3,000,000,000,000,000 wei
```

The sender loses more than the recipient gains because the fee is a different flow. These equations assume distinct sender and recipient, no intervening transactions, neither party receiving block fees, and no other balance adjustments. Do not diagnose a mismatch until checking those assumptions.

You can verify arithmetic without floating-point ETH values:

```bash
python3 - <<'PY'
value = 3_000_000_000_000_000
used = 21_000
price = 2_000_000_000
fee = used * price
print(fee)
print(-(value + fee), value)
PY
```

Python underscores make digits readable without changing their value. `*` multiplies, unary `-` negates, and `print` displays integers. The quoted `PY` delimiter passes the intervening lines to Python without shell expansion. Output is `42000000000000`, followed by `-3042000000000000 3000000000000000`. These are illustrative inputs, not values to paste into your evidence. For observed balances, subtract their integer wei values in the same way; do not round through decimal floating-point ETH.

## 1.2.4 — Worked local transfer: preserve the chain context

Start a fresh Anvil node using setup's command in Terminal A. In Terminal B, set `RPC_URL`, `ALICE` and `BOB` from your node. Keep the chain idle except for your commands. This example uses 0.003 ETH; your independent exercise changes the amount.

```bash
cast chain-id --rpc-url "$RPC_URL"
cast nonce --rpc-url "$RPC_URL" --block latest "$ALICE"
BEFORE=$(cast block-number --rpc-url "$RPC_URL")
cast block --rpc-url "$RPC_URL" "$BEFORE" --field hash
cast balance --rpc-url "$RPC_URL" --block "$BEFORE" "$ALICE"
cast balance --rpc-url "$RPC_URL" --block "$BEFORE" "$BOB"
TX=$(cast send --rpc-url "$RPC_URL" --from "$ALICE" --unlocked \
  --async --value 0.003ether --gas-limit 21000 \
  --gas-price 3gwei --priority-gas-price 1gwei "$BOB")
printf '%s\n' "$TX"
cast tx --rpc-url "$RPC_URL" "$TX"
cast receipt --rpc-url "$RPC_URL" "$TX"
AFTER=$(cast receipt --rpc-url "$RPC_URL" "$TX" blockNumber)
cast block --rpc-url "$RPC_URL" "$AFTER" --field hash
cast balance --rpc-url "$RPC_URL" --block "$AFTER" "$ALICE"
cast balance --rpc-url "$RPC_URL" --block "$AFTER" "$BOB"
cast nonce --rpc-url "$RPC_URL" --block "$AFTER" "$ALICE"
```

`cast nonce` reads the plain sender's transaction count at the chosen state. `cast send` requests a transfer; it changes state once executed, unlike balance queries. `--async` returns the hash without waiting for a receipt. The shell captures it in `TX`; print and retain it immediately. `--gas-price` is the max fee cap for this type-2 send, and `--priority-gas-price` is the priority cap; omitting `--legacy` uses the modern fee path on this node. `--gas-limit` sets a resource ceiling, not the fee. `cast tx` reads transaction details, and the optional `blockNumber` field on `cast receipt` selects that receipt field into `AFTER`. The fixed heights let you compare the states bracketing this transaction.

On the default fresh node expect chain ID 31337, sender nonce 0, height 0 before and height 1 after. The two initial balances are each 10,000 ETH in wei. The transaction record should show Alice as sender, Bob as destination, empty input, the requested value, nonce 0 and type 2. The receipt should show success, gas used 21,000, and the inclusion block identifiers. The final sender nonce should be 1. Hashes and actual effective price depend on your run; the synthetic 2-gwei arithmetic is not an expected-price assertion.

The send returns a `0x` plus 64-hex-digit hash. The receipt's important fields have this shape (placeholders are descriptions, not usable values):

```text
transactionHash       0x<this transaction's hash>
blockNumber           1
blockHash             0x<this run's inclusion block hash>
status                1 (success)
gasUsed               21000
effectiveGasPrice     <integer wei per gas from this receipt>
```

Cast versions may format values differently. Raw RPC represents quantities in hex (`0x1` means decimal 1); human-readable Cast fields usually display decimal. Do not interpret a hex string as a decimal number. Module 02 examines raw JSON-RPC systematically. Check that the receipt names your transaction and the block you queried before using its fee fields. Record exact output, then calculate with that price and compare both observed deltas to §1.2.3's equations.

## 1.2.5 — Three different failure situations

**Rejected before inclusion:** the node refuses an invalid request, for example one whose sender cannot cover its cost. That request has no mined execution fee or mined receipt. This does not imply any earlier timed-out request was rejected. It is a statement about a particular rejected request.

**Included execution failure:** receipt status 0 means top-level (overall transaction) execution failed. The ordinary value transfer and reverted application writes/logs (event records) do not survive, but execution gas is charged and the sender nonce is consumed. An explicit contract check can reject an operation even with plenty of gas. Running out of gas is another failure mode; raising the limit does not fix a false authorization check.

For a worked failed-call record, suppose a transaction attempted 9,000 wei of value, used 30,000 gas, paid 2 gwei per gas, and has status 0. Its fee is 60,000,000,000,000 wei. Under the quiet-chain assumptions, the sender delta is minus that fee, and the intended recipient's delta is zero. It is incorrect to also subtract the reverted 9,000-wei transfer. This is a numerical record to interpret, not a contract you are expected to deploy before learning Solidity.

**Missing evidence:** a timeout, missing receipt or disconnected endpoint does not establish either rejection or included failure. A timeout tells you the client did not obtain a timely answer. A missing receipt can mean pending, unknown to that endpoint, or no longer in its history. Status 0 is an actual receipt field; absence of a receipt is not status 0.

## 1.2.6 — Nonces, replacement and retry reasoning

For a plain EOA, transaction nonces order its sends: the next after nonce 0 is normally nonce 1. Two competing transactions with the same sender nonce cannot both occupy that position in one canonical history. A **replacement** is a different transaction using that same position, subject to the node's acceptance/fee rules. Rebroadcasting identical signed bytes keeps the same hash and nonce. Sending with a new nonce creates a distinct transaction, even when destination, amount and input look identical.

Suppose a deposit transaction with nonce 4 was accepted but your terminal lost its response. Resending the business request with nonce 5 can create a second deposit. The contract may legitimately allow both. A sender nonce advancing only shows that some transaction consumed a position; it does not identify its business effect. Match the transaction's destination, value and input, then its receipt and eventually application records. A nonce alone cannot prove which deposit happened.

For a known transaction, read rather than send again:

```bash
cast tx --rpc-url "$RPC_URL" "$TX"
cast receipt --rpc-url "$RPC_URL" --async "$TX"
cast nonce --rpc-url "$RPC_URL" --block latest "$ALICE"
cast nonce --rpc-url "$RPC_URL" --block pending "$ALICE"
cast rpc --rpc-url "$RPC_URL" eth_getTransactionReceipt "$TX"
```

The `--async` receipt lookup returns promptly if no receipt exists; ordinary receipt lookup can poll while waiting. `latest` concerns included state; `pending` asks for that node's pending view, which is not a global inventory of all submitted requests. The raw receipt method returns a result object when known or `null` when no receipt is supplied. Cast prints the RPC result rather than the full request envelope. None of these reads initiates a replacement.

If the transaction record has no inclusion block, it may be pending. If the endpoint returns no record, it may be unknown there. Preserve uncertainty and investigate endpoint/chain identity, the saved transaction and relevant state before another value-moving operation. Module 09 develops an operational runbook; you already have enough concepts to reject “no receipt, therefore safe to repeat.”

## 1.2.7 — Troubleshooting and knowledge checks

A connection failure is not a failed transaction receipt. Check Terminal A and the explicit endpoint first. If `TX` is empty or contains error text, do not run lookups pretending it is a hash; preserve the send error and reconcile any uncertainty. A fee cap below the node's base fee can leave a transaction waiting; inspect terms rather than repeatedly submitting new requests. Do not blindly raise gas for a contract requirement failure.

If your balance reconciliation fails, check units, distinct actors, selected block numbers, actual receipt price, other transactions and the block fee recipient. Use `cast block --rpc-url "$RPC_URL" "$AFTER" --field miner` to inspect the fee-recipient address; the historical field name does not imply proof-of-work mining. If that address is a party, account for fee income. Use `cast send --help`, `cast tx --help` and `cast receipt --help` for installed syntax. Never substitute a fee estimate for the actual receipt.

Before the exercise, explain:

1. Why do fee caps and actual fee answer different questions? (§1.2.2–4)
2. Why does a status-0 included call consume a nonce and ETH without paying its intended recipient? (§1.2.5)
3. Why can a missing receipt not be converted into status 0? (§1.2.5–6)
4. When could a second request be a second valid deposit? What evidence would you inspect first? (§1.2.6)

Complete the [independent exercise](exercises/lesson02/lesson02.md), then [Lesson 1.3](lesson03-blocks-and-finality.md). References: [Cast send](https://getfoundry.sh/cast/reference/send/), [transaction](https://getfoundry.sh/cast/reference/tx/) and [receipt](https://getfoundry.sh/cast/reference/receipt/) command references.
