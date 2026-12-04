# Architecture, implementation plan and threat model

The calculation engine is the sole authority and has no model dependency. JSON rule packs are year-specific, include sources and provisional review status. Adapters call the engine; a limited in-memory review workflow combines the CSV parser and reconciliation with calculations; it is not a complete filing workflow. Monetary values are Decimal. Unknown scope is rejected. No personal data storage is implemented.

## Threat model

Assets: tax records, identifiers, financial values. Threats: malicious files, AI prompt injection, unauthorized local users, browser access to local services, dependency compromise, data leakage into logs or Git, incorrect legal assumptions. The core has no network access, no logs and no arbitrary filesystem MCP tool. CSV has strict headers, categories and byte/row limits; raw values are untrusted data. JSON/CSV input is local, and a user's own files are their responsibility. The optional API is unauthenticated and must be bound to loopback; loopback does not protect against other local processes or all browser attacks. Avoid real data in this alpha. Cloud model tools may disclose inputs/outputs. Encryption, OS key storage, sandboxed parsers, robust access control and audit trails are NOT implemented. Never enter passwords or OTPs.

## Plan

1. Independent professional statutory review and golden cases; improve unsupported-case screening.
2. Secure encrypted workspace and audited evidence model, parsers using representative lawful fixtures and reconciliation workflow.
3. Test and harden MCP and API, authentication and client integrations.
4. Expand the experimental dashboard and reporting, independently verify ITR eligibility and add official schema mapping, without claiming portal acceptance.
5. Security review, locked dependency supply chain, cross-platform tests, then release. No automatic government submission.

Local source fetching is not automated. No new rule is enabled automatically. Official rule sources and review status must be rechecked before use; official guidance can be inconsistent (see AY 2025–26 rebate in rule pack).

## Dashboard implementation

The static, dependency-free HTML/CSS/JavaScript dashboard is served by the optional FastAPI application. This avoids a separate frontend toolchain during the alpha; it is not the requested React/TypeScript stack. It uses same-origin endpoints and no external assets, and keeps data in memory until explicitly exported as JSON. Verification and matching are not a substitute for complete evidence, eligibility review, or government schema validation. A restrictive content security policy and request size limit are defense-in-depth, not access control. No browser end-to-end or security audit has been performed.
