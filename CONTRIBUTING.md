# Contributing to Ethereum 0–100

GitHub is the canonical source and history. Use [issues](https://github.com/ajbeaver/Ethereum0-100/issues) for reproducible instructional defects and scoped proposals, and pull requests for reviewable changes. Never include private keys, seed phrases, account credentials, personal coursework or completed independent exercise submissions.

## Make an instructional claim reviewable

Identify the module/lesson/section, learner prerequisite, expected explanation or behavior, actual confusion/output, and a minimal reproduction where relevant. Include tool/compiler/EVM versions, node starting state and the command/result pair. Separate an example error from a learner assumption and from missing evidence. For unavailable public sources record retrieval date and failure instead of fabricating output. Do not test vulnerabilities on systems or assets you do not control.

Teach a mechanism before requiring it. Use a worked example distinct from the independent exercise; annotate commands/source and interpret outputs and limits. Keep meaningful prediction, implementation, threat reasoning and evidence requirements. New requirements need an identifiable teaching section or explicitly bounded primary-source research. Keep edition/network/source dates for time-sensitive material; EIP document state, production activation and research are separate claims.

## Repository boundaries

Only explicitly allowlisted files are public. `.gitignore` excludes other files by default to protect learner work. Add a new course file's exact root-relative path to that public manifest; never replace the allowlist with a broad wildcard. `course.json` lists canonical lesson/exercise/assessment paths and stable identities. Update it when navigation changes. Markdown stays the single source; generated HTML/PDF/archives and student responses do not become duplicate teaching inputs.

Keep code demonstrations in textbook fences with enough context to compile/run in disposable projects. Do not add exercise solution implementations or answer keys. External libraries retain their licenses and must have a documented version. The absence of a course-wide redistribution license is not permission to relabel all third-party material; ask the owner before relicensing.

## Checks before a pull request

Run `python3 scripts/check_course.py` for course structure, local links, code fences and tracked-artifact hygiene. `--external` additionally reports public URL availability; it is network dependent. Run `git diff --check`. Compile/test changed demonstrations and verify node commands in disposable directories, preserving versions and observations. Do not run unknown shell code from a source page merely because it is linked.

Update the appropriate coverage/validation report when teaching prerequisites, exercises or assessments change. Explain which commands/tests actually ran, what they established, and what remains untested. Passing a command is not proof of instructional adequacy. A clean learner trial is valuable evidence; do not claim one when only the author tested the material.

Keep commits scoped and PR descriptions centered on the concrete learning problem, resulting behavior, validation and limits. The separate Offband Learn application/publication work must respect [PUBLISH.md](PUBLISH.md) and must not modify production DNS/services as a side effect of editing curriculum.
