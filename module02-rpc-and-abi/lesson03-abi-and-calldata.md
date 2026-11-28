# Lesson 2.3 — Encode an interface and inspect the bytes

**Module:** [02 — RPC and ABI](README.md)\
**Prerequisites:** Lessons 2.1–2.2, hex/data distinctions, and integer conversion. The examples encode locally; no deployment or signing authority is required.

## Outcomes

Construct canonical signatures, separate a selector from arguments, trace static words and dynamic offsets, account for byte lengths/padding, and explain why correct encoding does not establish correct target behavior.

## 2.3.1 — An agreement about representation

An **application binary interface (ABI)** defines how typed values are represented as bytes at contract boundaries. A human can say “set the value to 42”; the EVM receives bytes. An ABI schema tells tooling which bytes represent an integer, an address, a string, return values or event fields. The bytes themselves are not self-describing.

The ordinary Solidity function-call convention begins with a four-byte **selector**: the first four bytes of Ethereum Keccak-256 of the canonical function signature. The signature contains function name and comma-separated canonical parameter types, without names, spaces or data-location keywords. Write `uint256` rather than its source shorthand `uint`. Return types do not participate. `setValue(uint256)` and `setValue(bytes32)` therefore select different type signatures even when a particular argument's raw word looks similar.

Use Cast's Keccak-based tools rather than Python's `hashlib.sha3_256`, which is a different hash function. You do not need to implement hashing to inspect encoding.

```bash
cast sig 'setValue(uint256)'
cast calldata 'setValue(uint256)' 42
cast calldata 'setValue(uint256)' 256
```

The selector is `0x55241077`. Both payloads begin with it. The first argument word ends in `2a` for 42; the second ends in `0100` for 256. Compare full output rather than treating the four-byte prefix as the whole request. These commands perform local encoding and send nothing to a node.

## 2.3.2 — Static values occupy words

A **word** in this ABI layout is 32 bytes. A `uint256` is an unsigned integer represented in big-endian order: more significant bytes first. The least significant portion appears at the right. A static address occupies a word with its 20 bytes right-aligned and twelve zero bytes to the left. This padding is part of the encoding; it does not mean addresses are 32 bytes long.

For one static integer, calldata consists of 4 selector bytes plus 32 argument bytes, totaling 36 bytes, or 72 hexadecimal digits after `0x`. The destination address is not part of that calldata; it belongs to transaction field `to`.

Inspect a different two-argument example:

```bash
cast calldata 'setQuota(address,uint256)' \
  0x0000000000000000000000000000000000001234 9
```

Split after eight hex digits of selector, then after every 64 hex digits. The first word ends in the supplied address, the second ends in `09`. Total length is 68 bytes. The source parameter names could change without changing these bytes; changing the type order would change their interpretation and selector.

A Boolean is encoded as a word with value 0 or 1. A fixed-size byte sequence such as `bytes4` has different alignment from an address: bytes occupy the left and are padded on the right. Do not infer a type from a pattern of zeros. The exercises require address/integer/string/bytes layouts, not every ABI type.

## 2.3.3 — Dynamic values use a head and tail

A string can have arbitrary byte length, so later arguments cannot all have fixed offsets if its contents sit inline. The ABI encodes a **head** with fixed-size entries and places variable-length contents in a **tail**. A dynamic argument's head entry is an offset in bytes measured from the start of the argument tuple, immediately after the selector.

```bash
cast calldata 'setLabel(string)' 'hi'
```

The argument region contains three words: offset 32 (`0x20`), byte length 2, then UTF-8 bytes `6869` followed by zeros to complete a word. Including the selector, this is 100 bytes. The zero padding does not increase the string's logical length. UTF-8 characters can consume multiple bytes; “two characters” is not a universal two-byte rule.

Now inspect a mixed tuple:

```bash
cast calldata 'tag(uint256,string)' 5 'cat'
```

There are two head words: integer 5, then offset 64 (`0x40`) because the tail starts after two words. At that offset, a length word says 3 and the contents begin `636174`. The tuple occupies four words: two head, one length and one padded contents word. Total calldata is 132 bytes. The offset does not count the selector's four bytes. Adding four to it as though it were a transaction-wide byte position is a common decoding error.

Dynamic `bytes` follows the same length-and-padded-content pattern for raw bytes. For `0x123456`, the logical byte length is three, not six hex digits. A `bytes32` is static and different from `bytes` containing 32 bytes. For multiple dynamic arguments each head offset locates its own tail; do not reuse the first offset for all of them.

## 2.3.4 — Independently inspect a payload

Copy a payload from `cast calldata` into this general inspection method, not a completed exercise answer:

```bash
python3 - <<'PY'
payload = "0x55241077" + "0" * 62 + "2a"
body = payload[2:]
print("bytes:", len(body) // 2)
print("selector:", body[:8])
arguments = body[8:]
for start in range(0, len(arguments), 64):
    word = arguments[start:start + 64]
    print(start // 2, word, int(word, 16))
PY
```

`[2:]` drops `0x`; `[:8]` selects four bytes as eight hex digits; the loop moves 64 digits (32 bytes) at a time. Output reports 36 total bytes, selector `55241077`, and argument at byte offset 0 with integer value 42. The displayed offset is relative to the argument region, matching ABI offset conventions. This numeric inspection is appropriate for integer/offset/length words, but not a reason to treat arbitrary content words as numbers.

For an address word, inspect its last 40 hex digits and verify the expected zero padding. For a dynamic value, decode the head offset, move that many bytes into the argument region, read the length, and consume only that many content bytes. Then account for padding to the next word boundary. Check both total length and component boundaries: a plausible last integer alone is weak decoding evidence.

## 2.3.5 — Return data, selectors and trust

Return values use ABI type encoding without an ordinary function selector. That is why a read command can specify `value()(uint256)`: the empty input tuple selects `value()`, while the return type tells Cast how to decode output. Return types can change a client's interpretation without changing the selector.

Four bytes provide a finite selector space, so different signatures can collide. An address can expose a fallback handler, proxy to other code or implement misleading behavior. A selector database is a clue, not proof of source or intent. Correctly encoding `release(uint256)` does not prove the target is your escrow or that it enforces the expected permission rules.

Verify chain/deployment identity, runtime behavior/source and trusted ABI before a real authorization. An ABI can accurately describe an unsafe contract; interface compatibility is not an audit. These distinctions matter to wallets that display transactions and to indexers that decode event bytes.

## 2.3.6 — Read the authoritative specification

The [Solidity 0.8.30 ABI specification](https://docs.soliditylang.org/en/v0.8.30/abi-spec.html) separates Function Selector, Argument Encoding and the formal encoding rules. For a bounded lookup, find the type and whether it is static/dynamic, then inspect the matching example. Read offsets relative to the enclosing tuple, not a guessed global file location. Record the documentation version when relying on a rule.

Do not attempt a universal decoder in this module. Decoding untrusted arbitrary payloads requires strict length/type/bounds checks. Your independent task applies these taught layouts to changed signatures and values, then explains what the bytes cannot establish.

## Knowledge checks and troubleshooting

Explain why `uint` canonicalizes to `uint256`, why return types do not alter the selector, and why a two-word head places its first tail at byte offset 64. Compare dynamic `bytes` with fixed `bytes32`. Explain why an address word is wider than an address.

If Cast rejects a signature, remove parameter names/spaces and use canonical types. If word lengths look wrong, count bytes rather than hex characters and exclude `0x`. If text decodes oddly, distinguish UTF-8 bytes from character count. If an output seems plausible but cannot be reconciled with the schema, do not silently slice until it fits.

**Next:** [Exercise 2.3](exercises/lesson03/lesson03.md), then the [module assessment](assessment.md). Continue to [Solidity Foundations](../module03-solidity-foundations/README.md). Primary specification checked 2026-11-27.
