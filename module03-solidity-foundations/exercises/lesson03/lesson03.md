# Exercise 3.3 — Callers and errors

**Textbook:** [Callers and errors](../../lesson03-callers-and-errors.md)

## Readiness

Complete Lessons 3.1–3.3. Use a new project, fresh local node and distinct Alice/Bob. No factory or account-abstraction implementation required.

## A — Predict

Trace `msg.sender` in Bob → target and Bob → relay → target. Predict the result of positive value to a nonpayable function, and distinguish the error from a requirement for positive value.

## B — Implement an operator-controlled meter

Build `src/GatedMeter.sol` with constructor `(address initialOperator)`, nonzero immutable operator, `reading()` getter, and `overwrite(uint256 newReading)` allowed only to the operator. Reject other callers with a custom error carrying their address. Document the error signature. Demonstrate authorized committed progress and an unauthorized simulation, inspecting reading before/after each and retaining actual evidence.

Also use the textbook ForwarderDemo in a separate demo project to observe how the authorized wallet's outer call can fail at the immediate-caller boundary. Do not copy it into GatedMeter as an authorization bypass. No deliberately mined failure is required.

## C — Evaluate construction authority

A factory creates an operator-controlled instance using a constructor that assigns `msg.sender`. Identify the authority granted and describe how you would test explicit intended ownership across direct/factory creation. A written test plan is enough before Module 05's fixture workflow.

## Submission and prerequisite check

Keep your source/configuration in the independent project and predictions/transcript/design in `lesson03-answers.md`. §3.3.1–2 teaches context/check/error, §3.3.3 observation, §3.3.4 relay/factory reasoning and §3.3.5 failure stages. Module 05 will use the documented GatedMeter ABI for independent testing.

**Status:** Not submitted
