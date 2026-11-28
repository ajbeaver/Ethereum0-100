# Lesson 6.3 — Keep assets and obligations separate

**Module:** [06 — Smart-contract security](README.md)

**Prerequisites:** Lessons 6.1–6.2 and Module 05's model-based tests. You should be able to follow a callback and distinguish authority from delivery. No financial accounting background is assumed.

## 6.3.1 — Define the quantities before writing assertions

Let **B** be the contract's native-ETH balance, **A** its total active deposit principal, and **C** its total unpaid settlement credit. **Assets** are the ETH actually held. **Liabilities** are recognized obligations to users. A simple escrow's solvency relationship is `B >= A + C`. Equality may hold during ordinary activity; inequality permits unsolicited ETH that does not create new claims.

A user's public wallet balance is not their credit in the escrow. A contract balance does not reveal which payer/payee owns its obligations. A zero final balance is also weak evidence: funds could have gone to the wrong owner while the aggregate still reaches zero. Review per-record ownership, per-user credits and aggregate totals together.

A **transition invariant** constrains how one operation changes these quantities. A **state invariant** must hold at the points you claim to expose consistent state, including external callback boundaries. Solidity's checked arithmetic prevents some accidental underflow; it does not stop adding a valid number to the wrong user's credit or counting one obligation twice.

## 6.3.2 — Work through the accounting independently

Suppose a vault starts with 19 wei of assets, 11 active and 5 unpaid, leaving a 3-wei surplus. Releasing an active 4-wei deposit creates a payee credit; it does not send ETH yet. The accounting is:

| Transition | B | A | C | Explanation |
|---|---:|---:|---:|---|
| Initial | 19 | 11 | 5 | Surplus 3 |
| Release 4 | 19 | 7 | 9 | Obligation changes category |
| Withdraw 6 | 13 | 7 | 3 | Assets and credit both fall |
| Rejected withdrawal of remaining 3 | 13 | 7 | 3 | Propagated revert restores prior claim |
| Unsolicited 2 | 15 | 7 | 3 | Assets grow without new entitlement |

An open deposit of v increases B and A by v. Release/refund decreases A by v and increases the correct user's credit and C by v. Withdrawal decreases B and C by the successfully paid amount. Gas paid by an external sender is not another vault liability. A failed payout that propagates failure leaves all these quantities unchanged after rollback.

An aggregate test should calculate these expected deltas before executing, then assert getters and selected user credits after each operation. That is an independent oracle, meaning a test's source of expected behavior. Reading A/C from the implementation and merely asserting they equal themselves proves nothing.

## 6.3.3 — Trace a double-counting defect

A faulty settlement might mark a record Released and add v to credit but leave active principal unchanged. No ETH leaves, so `address(vault).balance` looks healthy. Nevertheless A+C grows by v despite no new asset. A repeated settlement might also add credit twice if the terminal-state guard is missing. Checked integer arithmetic happily represents both errors.

For an analogous worked micro-example, start with a mapping `pending[id]` and an aggregate `pendingTotal`. The settlement requirement is to remove the record's amount from the pending category and add exactly that amount to a recipient's owed category. Test the sum before/after, but also inspect the recipient's specific owed entry and the record's terminal state. An omitted decrement, wrong-recipient write and missing terminal guard are distinct defects and need distinct assertions.

In a test-only faulty variant, deliberately omit one required effect and show a previously justified assertion fails. Keep the mutant separate from the correct implementation. Do not weaken the assertion to accommodate it. This **mutation check** demonstrates that your test detects that particular regression; it does not establish that all possible bugs are detectable.

## 6.3.4 — Review across callbacks and event order

At withdrawal's external call, the caller's credit and unpaid total should already describe the post-withdrawal state. If an allowed callback enters another function, it must see coherent aggregates and ownership. A reentrancy guard on withdrawal alone does not establish that all other entry points preserve those relationships.

Logs are another externally consumed interface. Emitting a withdrawal event after effects but before interaction can preserve causal order if a recipient's callback legitimately creates another operation. A later revert removes the event along with state changes, so it does not leave a false successful payment log in the chain. This ordering will matter to the capstone indexer, which replays accepted events in transaction/log order. “Emit eventually” is not sufficient when nested calls can interleave logs.

Unsolicited ETH can be demonstrated locally with `vm.deal(address(vault), oldBalance + amount)` or Anvil's balance override. Explain that this is a test control, not evidence a production user can call a magic balance setter. Do not add a receive function to Lab Escrow merely to make a test convenient. A raw balance increase must not grant credit unless a defined application transition creates the obligation.

## 6.3.5 — Build a review argument, not a tool checklist

Begin with scope: assets, roles, invariants, entry points, external dependencies, supported networks and privileged powers. Follow each operation through success, rejection and callback paths. Check initialization, role changes, exact time boundaries, repeated actions, unauthorized callers, zero/oversized amounts, recipient failures and order-sensitive combinations. Use a role/action matrix and transition table to organize claims, not as a substitute for reading code.

Static analysis can flag suspicious patterns; fuzzing explores configured domains; symbolic/formal tools can establish properties under models and assumptions. All can miss a wrong specification, incomplete model, dependency change or unmodeled operational failure. A clean tool report does not mean “audited.” Independent review is useful because the person who chose the implementation may also choose tests that repeat its assumptions.

A finding should state a concrete violated property, attacker preconditions, minimal call sequence, expected versus observed state, asset/availability impact and a proposed remediation with regression test. Severity must follow the scope and reachable consequences, not just a famous vulnerability name. Preserve source/tool revisions so another engineer can reproduce the claim.

## 6.3.6 — Responsible handling and troubleshooting

Keep deliberately vulnerable contracts and attack fixtures local. For a suspected real issue, stop testing on live systems you do not control. Read the project's security policy and use its private reporting channel before sharing exploit details publicly. If no channel is visible, ask an official maintainer for reporting procedure without disclosing the exploit. A local disclosure draft is sufficient coursework; no public issue or reward is required.

If a solvency assertion fails, first check whether the model counted a settlement twice or included the sender's gas in B. If totals pass but ownership fails, examine whose mapping key was used. If a failed payout loses credit, inspect whether failure was propagated or merely ignored. If an injected balance increase creates a claim, the implementation may be conflating assets with obligations. If the test never reaches the dangerous interaction, the attack fixture may be invalid rather than the code secure.

Security reasoning connects application code to modern wallets, token callbacks, dependencies, operators and indexers. It does not require mastering builder-market economics to establish that a particular payer cannot steal another's credit. Keep those advanced questions explicit rather than using them to obscure basic authority and conservation properties. See [Solidity security considerations](https://docs.soliditylang.org/en/v0.8.30/security-considerations.html) and the selected project's own security policy for authoritative scope.

## Knowledge checks

Why does settlement conserve A+C while withdrawal decreases it? Which three bugs can a correct aggregate hide? Why is solvency an inequality? What does a mutation test establish? What should a private finding contain? Complete the [exercise](exercises/lesson03/lesson03.md) and [assessment](assessment.md), then [Module 07](../module07-tokens-and-composition/README.md).
