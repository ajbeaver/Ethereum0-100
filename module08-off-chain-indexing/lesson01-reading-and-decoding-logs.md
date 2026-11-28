# Lesson 8.1 — From an RPC response to a trustworthy event stream

**Module:** [08 — Off-chain Indexing](README.md)

**Prerequisites:** Modules 02–04 for JSON-RPC, ABI words, events and receipt rollback. Python 3.12+ and SQLite must pass [setup](../setup.md). You need basic Python variables, functions, dictionaries, lists, exceptions and file I/O; the short bridge below introduces the networking and decoding operations used here. For a slower introduction, use Python 0–100 Modules 01–04 and Module 08's JSON material, linked from the course introduction. No third-party Python packages are required.

## Objectives and the pipeline

You will retrieve a bounded event range, distinguish unavailable evidence from an empty result, validate a known event schema, and order decoded events numerically. The goal is a reproducible chain-evidence pipeline, not a database that merely looks plausible.

An **indexer** reads source evidence and maintains a view useful to an application. Retrieval obtains bytes from a service; decoding interprets those bytes using a known schema; projection applies decoded facts to derived state. These should be separate functions. A saved response should be usable for decoding tests without a node, while a network error should not create an empty projection.

## 8.1.1 — Bridge from Python values to JSON-RPC

A Python dictionary maps keys to values; JSON serializes a corresponding data structure for transmission. `json.dumps` produces text, `.encode()` converts it to UTF-8 bytes, and `json.loads` reverses the JSON parsing. JSON numbers and Ethereum RPC hex quantities are different encodings. `int("0x10", 16)` gives 16; Python integers retain exact arithmetic for uint256 values.

In a disposable `indexing-demo/` folder, create a virtual environment as setup describes. The following complete read-only example requests chain ID, not the exercise's log import:

```python
import json
import urllib.request

endpoint = "http://127.0.0.1:8545"
request_body = {"jsonrpc": "2.0", "id": 1, "method": "eth_chainId", "params": []}
request = urllib.request.Request(
    endpoint,
    data=json.dumps(request_body).encode("utf-8"),
    headers={"Content-Type": "application/json"},
)
with urllib.request.urlopen(request, timeout=5) as response:
    envelope = json.loads(response.read())
if envelope.get("id") != 1 or envelope.get("jsonrpc") != "2.0":
    raise ValueError("unexpected RPC envelope")
if "error" in envelope:
    raise RuntimeError(envelope["error"])
if "result" not in envelope:
    raise ValueError("missing result field")
print(int(envelope["result"], 16))
```

With the course node running this prints `31337`. `with` closes the HTTP response; `timeout=5` prevents an unbounded wait. A transport exception means no usable answer was obtained. An RPC error is an answer reporting request failure. Invalid JSON is a decoding failure. A valid `result: []` for a log query means no matching logs were returned; it is not equivalent to any of those errors. Keep the original request and response when diagnosing a problem, excluding credentials if a remote endpoint ever uses them.

For a reusable function, accept method/params as inputs and return only a validated result. Do not catch every exception and return `[]`: that would convert a disconnected provider into a false history with no deposits. See the authoritative [execution API specification](https://github.com/ethereum/execution-apis) for method schemas, not an explorer's display conventions.

## 8.1.2 — Define the source before the filter

Our event schema is the Module 04 demonstration `Sampled(uint256 indexed sensor,address indexed sender,uint256 measurement)`, emitted by `SignalFeed.publish(uint256,uint256)`. The canonical signature omits argument names and `indexed`: `Sampled(uint256,address,uint256)`. Its Keccak hash is topic zero. The first indexed argument (sensor) occupies topic one, the second (sender) topic two; the unindexed measurement occupies one data word.

A topic hash alone does not identify an application. Anyone can deploy a contract emitting the same signature. Bind the stream to chain context, a particular deployment address and its verified creation evidence. A **filter** selects records; it does not prove the emitter's code was correct or the endpoint honest.

If you want live sample logs, deploy the textbook SignalFeed using Module 04's worked procedure in a fresh demo project, send two reports, and save its receipt/address/creation block. You may also build synthetic JSON records directly from the taught schema for decoder tests. Label synthetic fixtures explicitly: they test parsing, not real inclusion. Exercise 8.1 lets you choose this self-contained path so no student's earlier implementation is an undocumented dependency.

## 8.1.3 — Retrieve a bounded range

Set `FEED` to that demonstration deployment, and `FROM`/`TO` to explicit hexadecimal heights in its short history. Do not literally use placeholder words. Compute topic zero locally:

```bash
TOPIC=$(cast keccak 'Sampled(uint256,address,uint256)')
FROM=0x0
TO=0x2
cast rpc --rpc-url "$RPC_URL" eth_getLogs \
  "{\"address\":\"$FEED\",\"fromBlock\":\"$FROM\",\"toBlock\":\"$TO\",\"topics\":[\"$TOPIC\"]}"
```

This asks for the named address and signature in the inclusive range 0–2. Adjust the boundaries to your deployment and captured head; no report after `TO` can appear. `cast rpc` prints the method result, not the full RPC envelope. The result is a list, possibly empty. Each entry includes address, topics, data, block number/hash, transaction hash/index and log index. A receipt can contain several logs; transaction hash alone cannot uniquely identify one. A representative single entry is shown below with invented emitter/hash identifiers for readability; it is a schema demonstration, not captured inclusion evidence:

```json
{
  "address": "0x1111111111111111111111111111111111111111",
  "topics": [
    "0xd7dbe7ea33cfe0be40497a2e9e9b2ae03dd30299860b0c001ad6eae6e7241024",
    "0x0000000000000000000000000000000000000000000000000000000000000007",
    "0x0000000000000000000000002222222222222222222222222222222222222222"
  ],
  "data": "0x000000000000000000000000000000000000000000000000000000000000002a",
  "blockNumber": "0x2",
  "blockHash": "0xaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "transactionHash": "0xbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb",
  "transactionIndex": "0x0",
  "logIndex": "0x1",
  "removed": false
}
```

The signature topic was computed with Cast; topic one decodes to sensor 7, topic two to the padded sender ending in forty `2` digits, and data to measurement 42. The event's position is block 2/transaction 0/log 1, independent of its sensor value. The next section explains how to validate these words instead of guessing from their appearance.

For an indexed sender filter, the `topics` array has positional meaning: `[topic0, null, padded_sender]` leaves the ID unconstrained and constrains topic two. Pad the 20-byte address to a 32-byte word with twelve zero bytes on the left. A list at one position is an OR of values at that position; constraints across positions combine. Do not search for a matching address substring anywhere in the log.

Chunk historical queries into explicit intervals, such as 100–149 then 150–199. Range size is a provider capability, not a protocol guarantee. On a size/rate failure reduce the chunk or retry with limits; do not skip it and checkpoint later history. Capture endpoint, chain ID, filter, requested boundaries and end-block hash alongside each response. The official [eth_getLogs reference](https://ethereum.org/developers/docs/apis/json-rpc/#eth_getlogs) describes filtering; providers may impose additional limits.

## 8.1.4 — Validate bytes before interpreting them

A defensible decoder checks the emitter, expected topic zero, exactly three topics for this schema, and exactly 32 bytes of data. Validate every fixed-width hash and address. Require nonnegative numeric positions and reject removed logs during an ordinary canonical import. The RPC `removed` flag is useful evidence, not a substitute for the canonicality checks in Lesson 8.3.

This isolated word decoder teaches the conversion without supplying an exercise indexer:

```python
word = "0x" + "0" * 62 + "2a"
if not word.startswith("0x") or len(word) != 66:
    raise ValueError("not one ABI word")
raw = bytes.fromhex(word[2:])
print(len(raw), int.from_bytes(raw, "big"))
```

Output is `32 42`. Hex decoding rejects non-hex digits; `big` means most-significant byte first. For an address word, first require the initial twelve bytes to be zero, then retain the final twenty bytes and format them with `0x`. Silently slicing an arbitrary-length topic would accept malformed evidence. The topic-one integer and data integer use the same word conversion, but have different meanings because the schema assigns their positions.

Names do not authenticate semantics: a log named `Sampled` could describe a dishonest contract. Decoder validity means the record fits the schema and source policy, not that the business claim is true. The later escrow indexer also checks legal state transitions and reconciles against getters.

## 8.1.5 — Order the stream and preserve provenance

Sort by numeric `(blockNumber, transactionIndex, logIndex)`. For example, textual sorting places `"0x10"` before `"0x2"`, while numeric conversion correctly places block 2 before block 16. Logs within one transaction are ordered by their log positions. The transaction's sender nonce does not order events from unrelated senders; accepted block order does.

Store raw fields as well as decoded values. They let you distinguish “our decoder interpreted this incorrectly” from “the provider supplied different evidence.” Normalize address case for comparisons and preserve fixed-width bytes; do not turn hashes into integers and discard leading zeros. A source response should be reproducible from its recorded filter and chain/run context. A synthetic packet should state which fields were invented and what properties it cannot prove.

For Lab Escrow, ordering is part of correctness: opening precedes settlement, and settlement precedes withdrawal of that credit. Correctly decoded amounts applied in the wrong order can produce an impossible ledger. The observable chain order is evidence for replay; it is not proof the order was fair or free from MEV incentives.

## 8.1.6 — Test the deterministic part without a node

A minimal Python test can be an ordinary script using `assert observed == expected`; a false assertion raises `AssertionError` and gives a nonzero process exit. Choose expected values by manually decoding the fixture before running the decoder. Use separate cases for source filtering, byte widths, padding and numeric ordering so a failure identifies one assumption. To test rejection, call your decoder inside `try`, catch the specific expected `ValueError` outside it, and fail the test if no exception occurs. Do not catch every exception and count any crash as a passing malformed-input test.

Save fixtures with `json.dumps`/`Path.write_text` or a text editor; load them using `json.loads(Path("logs.json").read_text(encoding="utf-8"))`, importing `Path` from `pathlib`. The program should accept file paths you document rather than require a hidden working directory. Python's [unittest tutorial](https://docs.python.org/3/library/unittest.html#basic-example) is an optional later framework reference; plain deterministic assertion scripts satisfy this module's test requirement. No unit-test package installation is assumed.

## Troubleshooting and knowledge checks

A zero-length successful list can mean an empty range, wrong emitter, wrong topic, or a range before deployment. Inspect those inputs before assuming no activity. A hex parsing exception is not a reason to coerce the field to zero. Preserve the bad record and stop that batch. A provider that cannot serve old logs requires another documented evidence source, not fabricated historical rows.

Explain why emitter and topic are separate checks; identify which fields determine identity versus order; describe the difference between `[]`, `null`, RPC error and transport timeout; and decode one address word only after checking its padding. Revisit §§8.1.1–5 if any answer depends on guessing.

Complete the [independent exercise](exercises/lesson01/lesson01.md), then [persistence and replay](lesson02-persistence-and-replay.md). Python references: [json](https://docs.python.org/3/library/json.html) and [urllib.request](https://docs.python.org/3/library/urllib.request.html). Source semantics checked 2026-11-27; record installed Python/Foundry versions with your observations.
