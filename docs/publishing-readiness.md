# Publishing readiness — Offband Learn

The canonical source is Ethereum0-100 on GitHub. The comprehensive curriculum branch is separate from the later platform implementation. The revised platform requirement is self-hosting on the existing Offband infrastructure, **not Cloudflare Pages**. No website, production DNS, firewall, certificate or service changes are part of this curriculum commit.

## Content contract

`course.json` identifies the edition and ordered module/lesson/exercise/assessment paths. Text remains in canonical Markdown; a publisher reads those files, never duplicates lessons in a website-specific tree. Every page has a stable course/module/lesson identity and source link. Keep relative links, language-tagged code fences, plain-text diagram fallbacks, and dated specification/data references. The course-wide coverage report and source register explain validation limits and contemporary claims.

Do not use learner answer files or ignored local projects as publication inputs. Build from a clean Git revision and explicit manifest/allowlist. The worked mainnet observation is approved reference evidence, not a student's completed exercise. Starter packages may contain instructions, directory scaffolding and configuration selected for that task; never synthesize completed implementations, expected answer prose or finished tests as starters.

## Initial platform architecture

Build a static application with a deterministic build pipeline: render/sanitize canonical Markdown, generate navigation and a local search index, assign stable question IDs, and generate contextual Markdown/ZIP downloads at build time. Keep the runtime browser-only. Support textbook reading, inline editable answer areas, progress, and portable export/import without accounts, telemetry, grading services or a database. Students run terminals/Foundry/Anvil on their own machines; the web server never offers shell access, compilation or public RPC instances.

Store answers/progress locally with a versioned course/question schema. Browser storage is origin/profile/device-specific, can be cleared/evicted and is not a backup. The interface must show save failures rather than promise persistence. Export includes schema/course/content revision and learner-owned data; import validates type/size/IDs and handles conflicts without silently overwriting local work. Imported data is text, never executable HTML or JavaScript. Search and progress work without third-party requests. Future multi-course navigation should use course IDs rather than assume Ethereum-specific storage keys.

Use a restricted Markdown renderer/sanitizer, escaped code output, same-origin assets and strict CSP. Disallow raw scripts/active embeds and unsafe URL schemes; no inline event handlers or evaluated imports. Add HTTPS, MIME-sniffing/referrer/frame restrictions and a documented cache policy. Export/import controls and editable fields need keyboard labels, visible status and responsive layouts. Browser QA must cover refresh persistence, blocked storage, migration/version mismatch, malicious import, download contents, narrow screens and keyboard navigation.

A course-wide redistribution license has not been selected in this checkout. Resolve the owner's intended content/code licensing before a public redistribution release; preserve third-party library/source notices. This does not block curriculum review.

## Downloads and editions

Produce a Markdown course archive, per-module packs and contextual exercise ZIPs from manifest-listed canonical content. Include relative-link dependencies, edition/source SHA, references and prerequisites; do not imply live external sources or downloads are available offline. Include the local reference packet where needed. PDF generation is a later reproducible build stage requiring pinned renderer/fonts, code wrapping, tables, links and page-render inspection. Release archives and PDF outputs should identify the source revision and toolchain and include checksums. GitHub remains the canonical history/source/issue destination.

## Observed hosting boundary and next implementation

Read-only inspection on 2026-11-27 found `web01` reachable, nginx active, and its configuration test passing. It currently terminates HTTPS/proxies to a separate existing application host, rather than serving the old repository checkout as its static root. Existing local Offband rollout scripts describe an older arrangement and must not be blindly applied. The live allowlist includes existing company/app/tool/protocol/blog/services/newsletter hosts but not Learn. Preserve existing routes and certificate ownership.

Public DNS resolves **learn.offband.dev** through Cloudflare, consistent with the user's earlier created hostname and the live `.dev` domain. The proposed `learn.offband.com` did not resolve in this check; `.com` must not be silently substituted. Public proxy DNS does not reveal or verify the origin routing. Learn's origin route, TLS coverage and deployment service must be prepared in a separate reviewed platform change. Cloudflare may remain DNS/proxy, but it is not the hosting platform.

Before deployment, inventory current host/certificate/upstream ownership and relevant source-of-truth configuration. Build and test the static application separately; stage an immutable release, test nginx and HTTPS locally, and verify health/rollback before activation. If root access or account interaction is needed, provide a bounded executable with dry-run, preflight, backup and rollback rather than asking the user to improvise shell edits. Any host cleanup must be justified by actual live configuration and consumer evidence, not by obsolete scripts or guessed subdomains. No production change has been performed here.
