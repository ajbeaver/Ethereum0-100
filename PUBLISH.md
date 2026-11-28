# Offband Learn — Publishing and distribution

Ethereum 0–100 is intended to become a publicly accessible educational resource hosted under an Offband subdomain.

GitHub must remain the canonical source of course content and version history.

The course will eventually support:

- A responsive static website with textbook-style navigation and search.
- Individually accessible lessons, exercises, and assessments.
- Downloadable Markdown lessons and exercise packs.
- Generated module and full-course PDF editions.
- Versioned releases and downloadable course archives.
- Clear links to GitHub source files, issues, and contribution guidelines.

### Curriculum requirements

Write instructional content in portable Markdown, avoiding features that depend on a specific rendering engine.

Maintain consistent document headings, internal links, code-fence language identifiers, and source references.

Keep textbook demonstrations separate from student exercises and submissions.

Preserve the Markdown files as the canonical content. Do not introduce duplicate website-specific lesson copies.

Support reproducible publication by recording course editions, relevant tool versions, and source-verification dates.

Ensure that content can be transformed into HTML and PDF without losing important technical information.

Use local relative links wherever practical, and ensure downloadable packages contain everything needed to study offline.

### Architecture constraints

Prefer a static publishing architecture with minimal dependencies.

The hosting target is the existing Offband infrastructure through `web01`. Do not use Cloudflare Pages or another external hosting platform. Cloudflare may remain DNS/proxy only. The observed existing domain is `offband.dev`; `learn.offband.dev` resolves, while proposed `learn.offband.com` must not be assumed valid. Verify DNS, origin routing and TLS before deployment.

Do not introduce a database, user accounts, payment system, or third-party learning management service without a separately demonstrated requirement.

Do not implement the website during the curriculum rewrite.

Instead, create a concise publishing-readiness document identifying any necessary content conventions, build requirements, download formats, and integration considerations.

Do not modify Offband's existing production website or DNS configuration.

The initial Offband Learn application will be static and browser-local: responsive textbook navigation/search, inline exercise answers, browser-local progress/answer persistence, validated export/import, and contextual exercise/starter ZIP downloads generated from canonical Markdown and approved starter assets. Never ship completed exercise implementations in starter packages. Do not add accounts, server-side grading, telemetry, a database, remote Anvil, shell or Foundry execution services. Sanitize Markdown and use restrictive HTTPS/security headers. Document storage loss/device/origin limits and portable backups.

Keep curriculum and platform development separate. Complete and validate the course first, then establish the platform/content contract and implement a separate build/application change. Inspect the existing web01 architecture before preparing deployment; do not apply legacy configuration blindly. See [publishing readiness](docs/publishing-readiness.md).

The objective is to make Ethereum 0–100 publication-ready while preserving its usefulness as a standalone GitHub repository.
