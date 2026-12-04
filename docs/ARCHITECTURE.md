# Architecture, implementation plan and threat model

The calculation engine is the sole authority and has no model dependency. JSON rule packs are year-specific, include sources and provisional review status. Adapters call the engine; parsers and reconciliation are independent modules, not yet connected into a complete workflow. Monetary values are Decimal. Unknown scope is rejected. No personal data storage is implemented.

## Threat model

Assets: tax records, identifiers, financial values. Threats: malicious files, AI prompt injection, unauthorized local users, browser access to local services, dependency compromise, data leakage into logs or Git, incorrect legal assumptions. The core has no network access, no logs and no arbitrary filesystem MCP tool. CSV has strict headers, categories and byte/row limits; raw values are untrusted data. JSON/CSV input is local, and a user's own files are their responsibility. The optional API is unauthenticated and must be bound to loopback; loopback does not protect against other local processes or all browser attacks. Avoid real data in this alpha. Cloud model tools may disclose inputs/outputs. Encryption, OS key storage, sandboxed parsers, robust access control and audit trails are NOT implemented. Never enter passwords or OTPs.

## Plan

1. Independent professional statutory review and golden cases; improve unsupported-case screening.
2. Secure encrypted workspace and audited evidence model, parsers using representative lawful fixtures and reconciliation workflow.
3. Test and harden MCP and API, authentication and client integrations.
4. Dashboard, reporting, independently verified ITR eligibility and official schema mapping, without claiming portal acceptance.
5. Security review, locked dependency supply chain, cross-platform tests, then release. No automatic government submission.

Local source fetching is not automated. No new rule is enabled automatically. Official rule sources and review status must be rechecked before use; official guidance can be inconsistent (see AY 2025–26 rebate in rule pack).
