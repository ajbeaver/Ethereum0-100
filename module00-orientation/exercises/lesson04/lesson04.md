# Exercise 0.4 — Evaluate a debate and prepare a contribution

**Textbook:** [Lesson 0.4](../../lesson04-governance-and-contribution.md)\
**Starting state:** Complete Lessons 0.1–0.3. Keep all work local. No forum account, public message, PR submission, installation or code execution is required.

## A — Reconstruct the argument

Create `participation-review.md`. Read only EIP-7732 discussion posts 2–3, dated April 13, 2024, using the [participation source assignment](../../sources.md). Identify the shared goal, each position's claim, the distinction between relay trust and builder market structure, and evidence that could test the disputed assumptions. Fairly paraphrase both sides and state one unresolved question. A post's tone is not evidence of its technical correctness.

## B — Trace an engineering consequence

Read the assigned call 137 passage around `7732` and the following replies. Explain what a changed fork-choice rule could imply for test generation. Distinguish “someone raised a testing concern,” “the concern has an identified test strategy,” and “the strategy is demonstrated to work.” Determine which claims the passage supports. You are evaluating evidence, not implementing a consensus test generator.

Record source title, author/speaker where available, date, URL/revision and exact passage location for Parts A–B. Compare these historical records with the current-status method from Lesson 0.3; do not infer activation from the meeting. The source packet provides fallback paraphrases when access fails; label their use.

## C — Prepare a scoped contribution

Read README purpose and Contribution Workflow in the assigned execution-apis files. In `contribution-draft.md`, propose one small documentation clarification or investigation question suggested by your source-reading experience. It may be a hypothetical improvement; verify whether the current project already addresses it before calling it a defect.

Include audience/component, source basis, expected versus observed wording/behavior, a reproduction or inspection procedure, proposed narrow change, checks you would need, uncertainty, and whether the concern belongs in public documentation review or private security reporting. Explain how project review/CI differs from network adoption. Do not claim checks were run when you only read their instructions. No completed implementation or upstream submission is requested.

## Self-check

Can another reader distinguish your observations from your proposed explanation? Have you treated a forum post, meeting record, specification and contribution guide as different evidence? Does the proposed change respect project scope? If you found a potentially exploitable issue, keep details private and apply §0.4.6.

Prerequisites: §0.4.1–3 for governance, debate terminology and tracing; §0.4.4–5 for project navigation/report construction; §0.4.6 for disclosure/access handling. The packet defines test generator and fork choice for the assigned passage. Save both Markdown files beside this specification.
