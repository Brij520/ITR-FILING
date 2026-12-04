# Final implementation report — experimental foundation

## Implemented
Original Python Decimal ordinary-income calculator, source-linked AY 2025–26 and 2026–27 rule packs, strict scope assertions, comparison with user-attested old regime availability, CLI, optional local FastAPI endpoint and MCP stdio calculation tool, synthetic JSON example, mapped CSV extraction with row provenance, pairwise reconciliation and internal discrepancy gate. The CSV/reconciliation functions are not yet integrated into a user workflow. Competitor inventory, security/threat documentation, feature matrix, MIT license and cross-platform CI configuration are included.

## Actual local tests (2026-12-04)
- Python 3.11.2: `python3 -m unittest discover -s tests -v` — 10 tests passed, including 1,002 coarse monotonic checks.
- `python3 -m scripts.generated_check` — 100,002 deterministic generated monotonicity scenarios passed. This is not independent validation and does not establish correctness.
- Installed package in a temporary virtual environment and ran CLI from outside checkout successfully.
- With FastAPI 0.165.1 and MCP 1.30.0, a FastAPI TestClient request and direct MCP callable matched; MCP stdio initialization, tool discovery and structured calculation were exercised after correcting the output annotation. No client-specific integrations or deployed API were tested. FastAPI emitted a TestClient deprecation warning.
- CI is configured but has not been run on GitHub by this report. No official utility comparison, CA review, independent golden-case suite, property-based fuzzing, security audit or platform matrix results are claimed.

## Scope and caveats
Only resident individuals under 60 with salary and ordinary interest, gross ≤ ₹50 lakh, with an independently verified 80C claim if applicable. The input asserts absence of other income; no document screening can verify it. Standard deduction is applied once to aggregate salary. 80C eligibility and regime choice are not checked. No TDS, interest/fees, surcharge or actual refund. 2027–28 / Income-tax Act 2025 not supported. Rule packs are source-checked but NOT independently reviewed, and official guidance can conflict. Rounding and rebate need independent statutory and utility verification. Do not rely on results for filing.

There is no functional dashboard, workspace, encrypted storage, official Form 16/AIS/TIS/26AS or broker parser, automated reconciliation workflow, ITR form selection, official schema, filing package, release artifact, PDF/Excel reports, AI client configuration, automated rules monitoring or filing/submission. API is unauthenticated and may be accessed by other local processes; no production security review or complete malicious-input protections. Core has no third-party dependencies; optional packages are unlocked and require network installation. User-provided JSON size is not currently bounded. No production-ready or complete first-release acceptance claim.

## Remaining work
Complete professional statutory review and independently sourced reference cases; protect workspace data, add evidence ingestion and reconciliation, ITR eligibility and official schema validation, harden interfaces, web UI, client setup, reporting, rule monitoring, dependency locks and supply-chain checks, and professional/security review. See ROADMAP and feature matrix.

## Running
From the repository: `python3 -m packages.cli examples/salaried.json`, `python3 -m unittest discover -s tests -v`, and `python3 -m scripts.generated_check`. Optional setup and important privacy warnings are in README. Final filing and verification remain on the official government portal under taxpayer control.
