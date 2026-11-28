# Lesson 2.1 — Construct and interpret JSON-RPC requests

**Module:** [02 — RPC and ABI](README.md)\
**Prerequisites:** [Module 01](../module01-foundations/README.md), a running loopback Anvil, `RPC_URL`, `ALICE` and `BOB` from setup, Curl, and Python 3.12+. No Python HTTP programming or contract deployment is assumed.

## Outcomes

Construct a request from a documented method signature, distinguish transport failure from protocol error and missing evidence, convert integer quantities without damaging byte identifiers, and pin several observations to one chain state.

## 2.1.1 — Four boundaries in one command

Cast makes common tasks convenient. A raw request exposes what a client actually asks the node. **JSON** represents values with objects (`{}`), arrays (`[]`), strings, numbers, booleans and `null`. Object fields have quoted names; commas separate fields. Single quotes below protect the JSON from the shell; they are not part of JSON itself. **HTTP** carries that JSON body to an endpoint. **JSON-RPC** specifies the request and response envelope. Finally, your application interprets the result as Ethereum evidence.

```bash
curl --silent --show-error --fail-with-body "$RPC_URL" \
  -H 'Content-Type: application/json' \
  --data '{"jsonrpc":"2.0","id":17,"method":"eth_chainId","params":[]}'
```

`curl` is an HTTP client. `--data` sends a POST body, `-H` names its media type, `--silent` hides a progress meter, `--show-error` retains errors and `--fail-with-body` makes unsuccessful HTTP status codes fail while keeping their bodies. None of these options validates the Ethereum meaning of an HTTP-200 response.

Expected response on the course network:

```json
{"jsonrpc":"2.0","id":17,"result":"0x7a69"}
```

`jsonrpc` is the protocol version. `id` correlates the response with this request; 17 is neither chain ID nor block height. `method` chooses the node operation and `params` supplies its ordered arguments. The returned `result` is the method's value. Empty params are appropriate here because `eth_chainId` takes no arguments. Different clients may reorder JSON object fields without changing their meaning.

## 2.1.2 — Quantity is not byte data

Ethereum RPC **quantities** encode nonnegative integers as minimal hexadecimal strings. Decimal 16 is `"0x10"`; zero is `"0x0"`. **Data** represents bytes with two hex digits per byte. An empty byte sequence is `"0x"`; one zero byte is `"0x00"`. They are not interchangeable. A hash or address has fixed-size byte identity, including leading zeros; converting it to a number and reprinting it can lose that representation.

Use Python's integer conversion for quantities:

```bash
python3 - <<'PY'
height = int("0x20", 16)
chain_id = int("0x7a69", 16)
print(height, chain_id)
print(hex(height + 1))
PY
```

`int(text, 16)` interprets base-16 digits, `hex` converts an integer back to hex notation, and `print` displays it. Output is `32 31337`, then `0x21`. Python integers preserve large wei amounts exactly; floating-point ETH arithmetic adds avoidable rounding. The quoted `PY` delimiter passes the lines to Python unchanged. You can also run these lines in a Python file, but no source implementation is required in this lesson.

A JSON number and a quoted hex quantity are different JSON types. Methods expecting a quantity normally require the string, not an unquoted `0x20` token (which is invalid JSON). Consult the method's schema instead of guessing from how Cast formats a value.

## 2.1.3 — Build a balance request from its signature

The authoritative method documentation gives `eth_getBalance(address, block)` and a quantity result in wei. Capture a height first:

```bash
curl --silent --show-error --fail-with-body "$RPC_URL" \
  -H 'Content-Type: application/json' \
  --data '{"jsonrpc":"2.0","id":18,"method":"eth_blockNumber","params":[]}'
```

A fresh idle node returns `"result":"0x0"`. Keep the actual result; do not assume all labs are at zero. Now request the third prefunded account at that height. Replace both placeholders, keeping valid JSON quotes:

```bash
curl --silent --show-error --fail-with-body "$RPC_URL" \
  -H 'Content-Type: application/json' \
  --data '{"jsonrpc":"2.0","id":19,"method":"eth_getBalance","params":["PASTE_THIRD_ADDRESS","PASTE_HEIGHT_QUANTITY"]}'
```

The first argument identifies the account. The second selects state; it is not a transfer amount. On an untouched default account expect the quantity representing 10,000 ETH in wei. Decode your actual returned value with `int("PASTE_RESULT", 16)` and compare with `cast balance --block` at the same height. Placeholder strings deliberately fail until replaced; do not record them as executable evidence.

For shell variables rather than repeated pasting, construct the JSON with double quotes and escaped inner quotes:

```bash
BLOCK_HEX=0x0
curl --silent --show-error --fail-with-body "$RPC_URL" \
  -H 'Content-Type: application/json' \
  --data "{\"jsonrpc\":\"2.0\",\"id\":20,\"method\":\"eth_getBalance\",\"params\":[\"$ALICE\",\"$BLOCK_HEX\"]}"
```

Here the shell expands `ALICE` and `BLOCK_HEX`. Use `0x0` only when intentionally reading genesis. A literal `$ALICE` inside single-quoted JSON would not expand and would be an invalid Ethereum address. This is a shell/JSON boundary error, not a cryptographic failure.

## 2.1.4 — Pin state and retain identity

`latest` resolves the head independently for each request. Three sequential reads can observe three different blocks. To compare balances, obtain one height, query each balance with that quantity, and record the block hash from `eth_getBlockByNumber`:

```bash
cast rpc --rpc-url "$RPC_URL" eth_getBlockByNumber "$BLOCK_HEX" false
```

`false` requests transaction hashes rather than full transaction objects. The returned `hash` and `number` identify the observed block; retain endpoint and chain ID too. On a changing chain, recheck that height's hash around related reads. A fixed height alone does not prevent a reorg. Some APIs support hash-based block references under EIP-1898; investigate support before relying on them. This course first uses numbered reads with explicit hash checks.

After a real transfer on the same node, query both the old and new heights. Historical state at the old block is different from the new state, not “stale data” to be silently overwritten. A provider might lack retained historical state; an error then is a capability limit, not permission to substitute `latest`.

## 2.1.5 — Interpret errors at the correct layer

Try a deliberately invented read method:

```bash
curl --silent --show-error --fail-with-body "$RPC_URL" \
  -H 'Content-Type: application/json' \
  --data '{"jsonrpc":"2.0","id":21,"method":"course_noSuchMethod","params":[]}'
```

A typical response is an `error` object containing a code and message, often method-not-found code `-32601`, with HTTP status 200. The service answered, but the requested method failed. Invalid JSON may instead produce a parse error. Record the actual message because implementations vary.

A successful `eth_getTransactionReceipt` response can contain `result: null`. That means the endpoint supplied no receipt: pending, unknown, or absent from its selected history are possible. It is different from a receipt whose `status` is `0x0`. A refused TCP connection means no HTTP exchange succeeded; a timeout means the client lacks a timely answer. An HTTP 429 can indicate service rate limits. Treat transport, JSON parsing, JSON-RPC success and domain meaning as separate checks.

Never convert an unavailable balance to zero or a missing receipt to failed execution. Such defaults create false financial evidence. Retry policies must preserve whether a request is safe to repeat; public reads and value-moving operations need different handling.

## 2.1.6 — Locate rules and reason about the provider

Use the [Ethereum JSON-RPC method reference](https://ethereum.org/developers/docs/apis/json-rpc/) to find parameter order and result meaning. Use the [execution-apis specification](https://github.com/ethereum/execution-apis) for schemas and versioned source. The **Engine API** links execution and consensus clients; it is not the same exposure boundary as public application RPC. Do not expose an authenticated internal client interface simply because your application uses ordinary RPC.

Record source revision or date when making a compatibility claim. An endpoint may implement extensions or omit optional capabilities. A chain ID query helps detect accidental network mismatch but a dishonest service can lie about it. HTTPS protects a remote connection in transit, not the truth of its chain answers. Sensitive production actions require stronger provider/chain-verification policies than this loopback lab.

## Checks and troubleshooting

Explain the roles of URL, request ID, method and block argument. Decode a quantity without treating a hash as an integer. Explain why Curl exit zero can coexist with a JSON-RPC error. Identify what is unknown after a null receipt. Revisit §2.1.1–5 if any distinction is unclear.

For malformed JSON, compare quotes/brackets with the complete examples. For invalid params, inspect the documented types and argument order. For a missing historic state, check height and provider capability. For connection failure, confirm your local node and explicit port. Save failures and corrections in the transcript rather than editing them out.

**Next:** [Exercise 2.1](exercises/lesson01/lesson01.md), then [Calls and simulation](lesson02-calls-and-simulation.md). Source verification date: 2026-11-27; API behavior is checked on the course's installed Foundry version, not promised for every provider.
