"""Deterministic monotonicity sweep; not independent tax validation."""
from packages.tax_engine.engine import calculate
for year in ('2025-26', '2026-27'):
    previous = -1
    for i in range(50001):
        result = calculate({'assessment_year': year, 'salary': str(i * 100), 'interest': '0', 'deduction_80c': '0', 'resident_under_60': True, 'ordinary_income_only': True, 'old_regime_legally_available': True})
        current = int(result['new']['total_tax_rounded'])
        assert current >= previous, (year, i)
        previous = current
print('100002 monotonicity scenarios passed')
