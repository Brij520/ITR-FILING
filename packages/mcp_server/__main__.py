"""Optional local stdio MCP tool. Inputs and outputs may be sent to your AI provider."""
from mcp.server.fastmcp import FastMCP
from packages.tax_engine.engine import calculate
mcp = FastMCP('TaxSetu AI')
@mcp.tool(structured_output=True)
def calculate_tax(assessment_year: str, salary: str, interest: str, deduction_80c: str, resident_under_60: bool, ordinary_income_only: bool, old_regime_legally_available: bool) -> dict[str, object]:
    """Estimate ordinary income tax; not a filing-ready return."""
    try:
        return {'ok':True,'result':calculate(locals())}
    except ValueError as e:
        return {'ok':False,'error_code':'INVALID_OR_UNSUPPORTED_INPUT','message':str(e)}
if __name__ == '__main__': mcp.run(transport='stdio')
