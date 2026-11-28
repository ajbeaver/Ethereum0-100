# Lesson 8.2 — Persist evidence, replay meaning, commit progress

**Module:** [08 — Off-chain Indexing](README.md)

**Prerequisites:** Lesson 8.1's validated, numerically ordered records; Python dictionaries/lists, functions, exceptions and `with` blocks. This lesson introduces the SQLite operations required by the exercise. Use Python 3.12+; no separate database server or third-party package is required.

## Objectives and the storage model

Build a persistent journal with a unique identity, keep amounts lossless, and connect a derived projection and checkpoint through an atomic database transaction. Explain why deduplication in one table is insufficient if effects are repeated elsewhere.

## 8.2.1 — Three responsibilities, three claims

The **journal** retains accepted source logs. The **projection** is a convenient interpretation, such as the latest reading for each ID or each escrow owner's credit. The **checkpoint** records the end of the chain range those tables represent, including its block hash. A row count, a latest-reading value and a checkpoint height cannot substitute for each other.

Bind a database to a network and deployment record. Within that binding, a useful log identity is `(blockHash, transactionHash, logIndex)`. Store block/transaction/log positions separately for ordering. Including block hash distinguishes the same transaction's appearance in changed history; this does not mean both histories should remain in the canonical projection. Lesson 8.3 removes or rebuilds orphaned contributions.

A duplicate must mean identical source evidence. If the same identity arrives with different topics/data/emitter, stop: accepting arbitrary overwrite hides provider inconsistency or local corruption. A **unique constraint** makes the database reject or recognize repeated keys; it does not decide whether payloads agree.

## 8.2.2 — A small SQL vocabulary

SQLite stores tables inside one file. `CREATE TABLE` declares columns and constraints. `INSERT` adds a row, `SELECT` reads rows, `UPDATE` changes rows and `DELETE` removes them. A **primary key** uniquely identifies a row; `NOT NULL` forbids a missing value. SQL `NULL` is distinct from an empty string or integer zero. Use SQL parameters `?` for values rather than string concatenation, which causes quoting bugs and injection vulnerabilities.

This standalone demonstration stores incoming inventory messages, not blockchain logs or exercise answers. Run it in an empty disposable folder:

```python
import sqlite3

connection = sqlite3.connect("inventory-demo.sqlite", autocommit=False)
connection.execute("CREATE TABLE message (key TEXT PRIMARY KEY, quantity TEXT NOT NULL)")
connection.execute("CREATE TABLE progress (id INTEGER PRIMARY KEY CHECK(id=1), position INTEGER NOT NULL)")
connection.execute("INSERT INTO progress VALUES (1, 0)")
connection.commit()

messages = [("delivery-a", str(10**20)), ("delivery-b", "7")]
with connection:
    for key, quantity in messages:
        connection.execute("INSERT INTO message VALUES (?, ?)", (key, quantity))
    connection.execute("UPDATE progress SET position=? WHERE id=1", (2,))
rows = connection.execute("SELECT key, quantity FROM message ORDER BY key").fetchall()
print(rows)
print(sum(int(quantity) for _, quantity in rows))
connection.close()
```

The output lists both rows, then prints `100000000000000000007`. A fresh file is required because rerunning `CREATE TABLE` should fail visibly rather than silently mixing experiments. `fetchall()` obtains query rows as Python tuples; the underscore in the final comprehension means the key is not used in this calculation. Explicitly closing the connection releases its resources; `with connection:` commits or rolls back pending work but does not close the connection.

`autocommit=False` selects the explicit transaction behavior introduced in Python 3.12. The successful `with` block commits its writes; an exception escaping it rolls them back. The schema and initial progress row were committed first. `autocommit=True` would not give this block the intended atomic grouping. Consult [Python transaction control](https://docs.python.org/3/library/sqlite3.html#transaction-control) for the installed-version semantics.

## 8.2.3 — Integers are not all the same domain

Solidity uint256 can represent values larger than SQLite's signed 64-bit INTEGER. Binding `10**20` directly as an SQLite integer can fail; coercing through a floating-point value can lose digits. Persist arbitrary amounts as canonical decimal TEXT, then use Python `int` for arithmetic and serialize back to decimal text. Canonical means nonnegative digits with no unnecessary leading zeros, with zero stored as `"0"`.

Do not rely on `SUM(amount_text)` for uint256 accounting. SQLite may coerce text to bounded integers or floating point; use Python arithmetic. Also, string sorting puts `"100"` before `"9"`. Sort chain positions as integers and only use amount text as a lossless representation. Python's JSON encoder can emit large numbers, but many consumers cannot represent them exactly; expose wei values as decimal strings when that is the interface convention.

In your chain journal, keep raw topics/data unchanged and store decoded integer values separately. This preserves the ability to repair decoding without refetching every source record. A value fitting the ABI word does not guarantee a legal application transition; the projector must check semantics too.

## 8.2.4 — Idempotency must cover effects

**Idempotent import** means importing identical evidence again leaves the same logical result. Suppose a source message credits 7. A retry must leave credit at 7, not 14. Deduplicating the journal but unconditionally adding credit every time still creates 14.

The core pattern is: check or insert identity; verify a conflicting existing payload is identical; apply effects only for newly inserted evidence; update progress inside the same transaction. SQLite's `ON CONFLICT ... DO NOTHING` can avoid a duplicate insertion, and the returned cursor's `rowcount` identifies whether a row was inserted. Demonstrate that small mechanism against the inventory table:

```python
connection = sqlite3.connect("inventory-demo.sqlite", autocommit=False)
cursor = connection.execute(
    "INSERT INTO message(key, quantity) VALUES (?, ?) ON CONFLICT(key) DO NOTHING",
    ("delivery-a", str(10**20)),
)
print(cursor.rowcount)
connection.commit()
connection.close()
```

On the existing inventory file with the connection reopened, this prints `0`. You must still fetch the stored row and compare quantity before calling it an identical duplicate. A new key would print `1`. This fragment teaches the insertion decision; it is not a complete blockchain ingestion function.

There is another useful architecture for short histories: store the deduplicated journal, then rebuild the projection from its canonical ordered records. A rebuild starts from an empty derived view, applies each event once and verifies invariants. Do not rebuild by appending to yesterday's totals. In this course, a full replay is an acceptable clarity/performance tradeoff for a small local chain.

## 8.2.5 — One import batch, one atomic state transition

A **database transaction** groups writes so observers see either the committed batch or its previous state. It is unrelated to the Ethereum transaction whose logs you are importing. Name both explicitly when discussing failures.

Imagine three failure points. If events commit but the checkpoint does not, a restart requests them again; correct idempotency avoids double application. If the checkpoint commits first and events never do, a restart skips missing evidence. If the journal commits but the projection does not, both tables disagree despite plausible progress. Put journal writes, persisted projection updates and checkpoint advancement in one database transaction to avoid all three partial commits.

A successful empty range still advances the checkpoint, because “no matching events through block H with hash X” is a meaningful observation. A failed fetch or failed decode does not. Commit empty-range progress only after validating the requested boundaries and current end-block hash. Include `height` and `block_hash` in progress, not just a row count.

To test rollback with the inventory example, reopen the connection, enter `with connection:`, insert a new message, then `raise RuntimeError("injected crash")` before updating progress. Catch the exception outside the block and query both tables. Here is an executable continuation after the inventory example:

```python
connection = sqlite3.connect("inventory-demo.sqlite", autocommit=False)
try:
    with connection:
        connection.execute("INSERT INTO message VALUES (?, ?)", ("delivery-c", "13"))
        raise RuntimeError("injected crash")
except RuntimeError:
    print("batch rolled back")
print(connection.execute("SELECT COUNT(*) FROM message WHERE key=?", ("delivery-c",)).fetchone()[0])
print(connection.execute("SELECT position FROM progress WHERE id=1").fetchone()[0])
connection.close()
```

Expected output is `batch rolled back`, then `0`, then `2`. The new message is absent and progress unchanged. Catching the exception inside the transaction block and continuing would prevent the context manager from seeing the failure; think deliberately about exception placement.

## 8.2.6 — Replay a latest-value view

A latest-reading projection maps each reading ID to the value of its last accepted event. Initialize an empty dictionary, traverse numerically ordered logs, and assign the decoded value at each ID. If ID 3 receives 11 then 19, its final value is 19; the journal still retains both observations. Sorting by the value rather than the event position would compute the wrong notion of latest.

For escrow, an event changes several related values: deposit state, active principal and owner credit. An invalid settlement must not partly update the projection. Treat projector checks like onchain preconditions: require the expected earlier state and matching amount/party, then apply effects coherently. The journal is evidence; the projection is your interpretation; a checkpoint does not make a faulty projector correct.

## Troubleshooting, misconceptions and checks

A locked database can mean another writer holds a transaction; the course assumes one writer. Do not solve it by disabling integrity checks. An “integer too large” failure needs lossless representation, not a smaller test amount. A duplicate row error needs an explicit identity policy, not a new random key on every retry.

Explain how a deduplicated journal could still double credit; show why progress must include an empty range; distinguish SQL ordering of decimal strings from Python integer arithmetic; and trace the four states before/after an injected batch exception. If you cannot predict the inventory example's result, repeat it in a fresh file before attempting the [exercise](exercises/lesson02/lesson02.md).

Next: [recovery from changed history](lesson03-reorg-recovery.md). SQLite/Python semantics checked 2026-11-27; record your actual SQLite and Python versions with test evidence.
