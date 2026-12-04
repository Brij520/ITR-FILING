# TaxSetu AI

**India's Open-Source AI Tax Infrastructure** — experimental, local-first tax estimation foundation. Not tax advice, filing software, an ERI, or government-approved. Independent professional review is required. No taxpayer information is needed to run the synthetic example.

## What works today

- Deterministic Decimal calculation for resident individuals under 60 with only ordinary salary and interest, gross income ≤ ₹50 lakh, AY 2025–26 and 2026–27. Old regime supports a user-verified 80C amount only. Gross salary is aggregated across employers; standard deduction is applied once.
- Slabs, standard deduction, 87A rebate and new-regime rebate marginal relief, cess and rounding. Compare regimes only when the user attests the old regime is legally available. 80C eligibility must be independently verified.
- CLI, optional local FastAPI and MCP interfaces call the same engine. A standalone mapped CSV parser and reconciliation primitive are available as Python functions; they do not create a workspace or filing package.

**Not a first usable filing release.** No form recommendation, official schema validation, document vault, official document extraction, persistent workspaces, dashboard, encrypted storage, TDS, surcharge, special-rate income, house property, business, capital gains, senior/non-resident support, filing or upload. The engine cannot detect omitted income: users must truthfully attest scope. No reviewed golden cases or independent CA sign-off yet. See [feature matrix](docs/SUPPORTED_FEATURES.md) and [report](FINAL_IMPLEMENTATION_REPORT.md).

## Quick start

Python 3.11+ (3.12 recommended). Core has no third-party runtime dependency. From a reviewed checkout:

```sh
python3 -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install .
taxsetu examples/salaried.json
python -m unittest discover -s tests -v
```

Or without installation: `python3 -m packages.cli examples/salaried.json`. No automatic uploads or telemetry. Files you provide are read locally; do not commit real returns. To uninstall `pip uninstall taxsetu-ai` and delete the virtual environment. Use an offline environment after dependencies are installed; optional packages require downloading separately. Not yet lockfile-pinned or release-built; do not treat installation as reproducible release packaging.

### Optional interfaces

`pip install '.[api]'` then `uvicorn apps.api.main:app --host 127.0.0.1 --port 8000` from the checkout. POST the same JSON as the sample to `/calculate`. Local API has no authentication: do not expose it to a network; other local users/processes may access it. API package is not yet included in the installed distribution. Stop with Ctrl-C.

`pip install '.[mcp]'` then `python -m packages.mcp_server` starts a stdio server exposing only `calculate_tax`. MCP stdio discovery and calculation were tested with MCP SDK 1.30.0; client configuration is not yet verified. MCP clients, especially cloud AI providers, may transmit inputs and outputs externally. Review client privacy and permissions first. MCP does not grant filesystem access. No client integration is represented as tested.

## Data and filing

Input is an **internal estimator JSON**, not an ITR or government schema. See `examples/salaried.json`. Values are decimal strings in rupees; unknown fields, floating point numbers, out-of-scope inputs and unrecognized years are rejected. User eligibility assertions are not verified. Do not send portal passwords, OTPs or e-verification codes. The taxpayer must use the official [income tax portal](https://www.incometax.gov.in/) to review, pay, submit and e-verify; this project performs none of these steps.

Architecture: CLI / optional API / MCP → deterministic `packages.tax_engine` → versioned `rules/`. Independent parser and reconciliation functions are experimental and not yet orchestrated. See [architecture and threat model](docs/ARCHITECTURE.md).

## Contributing

See [CONTRIBUTING](CONTRIBUTING.md), [SECURITY](SECURITY.md), [PRIVACY](PRIVACY.md), [roadmap](ROADMAP.md) and [competitor analysis](docs/COMPETITOR_ANALYSIS.md). MIT licensed; see [LICENSE](LICENSE). Do not copy competitors' code without legal review.
