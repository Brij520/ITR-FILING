# Supported features matrix

Status refers to this experimental estimator, not production readiness.

| Feature | Status | Boundary |
|---|---|---|
| AY 2025–26 / 2026–27 ordinary salary + interest | Partial | Resident individual under 60; gross ≤ 50 lakh; no other heads or special rates; source checked, professional review pending |
| 80C | Partial | User supplies independently verified eligible amount ≤ 150,000; no eligibility assessment |
| Regime comparison | Partial | Caller attests old regime availability; legal eligibility not determined |
| CSV | Partial | Explicit `category,amount` format only; provenance row number and unverified status; not official document parsing |
| Reconciliation | Partial | In-memory mapped CSV category totals versus entered values; manual verification; no missing-document detection |
| Worksheet validation | Partial | Discrepancy gate only; no schema or eligibility checks |
| CLI | Supported for narrow scope | Internal JSON only |
| MCP, API | Experimental | Optional dependencies; basic local API and MCP stdio smoke tests passed; no client or security audit |
| TY 2026–27 / Act 2025 | Unsupported | No mixed-year inference |
| ITR selection, forms, business, capital gains, HRA, house property | Unsupported | Seek professional review |
| Document vault, OCR, official forms, upload, e-filing | Unsupported | No encryption, authentication or production workflow |
| Web dashboard, JSON review report | Experimental | Local session, simple CSV and calculator only; no persistence, encryption or official validation |
| Persistent workspaces and PDF/Excel reports | Unsupported | Roadmap only |
| Official schema/business validation | Unsupported | No schema has been fetched or verified |
