"""Narrow, fail-closed ordinary-income computation; amounts are rupees."""
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path
import json

RULES = Path(__file__).resolve().parents[2] / 'rules'
D = Decimal

class Unsupported(ValueError):
    pass

def money(value):
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise ValueError('Amounts must be decimal strings or integers, not floats')
    try:
        n = D(value)
    except InvalidOperation as exc:
        raise ValueError('Invalid amount') from exc
    if not n.is_finite() or n < 0 or n > D('5000000') or n.as_tuple().exponent < -2:
        raise ValueError('Amount must be 0–5000000 with at most two decimal places')
    return n

def round10(n):
    return (n / 10).quantize(D('1'), rounding=ROUND_HALF_UP) * 10

def calculate(data):
    if not isinstance(data, dict):
        raise ValueError('Input must be an object')
    required = {'assessment_year','salary','interest','deduction_80c','resident_under_60','ordinary_income_only','old_regime_legally_available'}
    if set(data) != required:
        raise ValueError('Input fields must be exactly: ' + ', '.join(sorted(required)))
    if data['assessment_year'] not in ('2025-26','2026-27'):
        raise Unsupported('Assessment year unsupported')
    for k in ('resident_under_60','ordinary_income_only','old_regime_legally_available'):
        if type(data[k]) is not bool:
            raise ValueError(k + ' must be a boolean')
    if not data['resident_under_60'] or not data['ordinary_income_only']:
        raise Unsupported('Only resident individuals under 60 with salary and ordinary interest are supported')
    salary, interest, deduction = (money(data[k]) for k in ('salary','interest','deduction_80c'))
    if salary + interest > 5000000:
        raise Unsupported('Gross income above 50 lakh is not supported; surcharge requires review')
    if deduction > 150000:
        raise ValueError('80C claim exceeds 150000; only verified eligible contributions may be entered')
    rules = json.loads((RULES / ('ay' + data['assessment_year'] + '.json')).read_text())
    def regime(name):
        r = rules[name]
        standard = min(salary, D(r['standard']))
        claim = min(deduction, salary - standard + interest) if name == 'old' else D(0)
        taxable = round10(max(D(0), salary - standard + interest - claim))
        tax = D(0); lower = D(0)
        for ceiling, rate in r['slabs']:
            upper = D(ceiling) if ceiling else taxable
            tax += max(D(0), min(taxable, upper) - lower) * D(rate)
            lower = upper
            if taxable <= upper: break
        threshold, limit = D(r['rebate_threshold']), D(r['rebate_max'])
        rebate = min(tax, limit) if taxable <= threshold else D(0)
        # 87A new-regime marginal relief for income just above the rebate threshold.
        if name == 'new' and taxable > threshold:
            rebate = max(D(0), tax - (taxable - threshold))
        after = tax - rebate
        cess = after * D('0.04')
        return {k: str(v) for k,v in {'salary_standard_deduction':standard,'deduction_80c':claim,'taxable_income':taxable,'slab_tax':tax,'rebate_and_marginal_relief':rebate,'cess':cess,'total_tax_rounded':round10(after + cess)}.items()}
    new = regime('new'); old = regime('old') if data['old_regime_legally_available'] else None
    return {'assessment_year':data['assessment_year'], 'rule_id':rules['id'], 'source_url':rules['source_url'], 'review_status':rules['review_status'], 'new':new, 'old':old, 'lower_calculated_regime': ('new' if old is None or D(new['total_tax_rounded']) < D(old['total_tax_rounded']) else 'old' if D(old['total_tax_rounded']) < D(new['total_tax_rounded']) else 'tie'), 'warnings':['Estimate only; eligibility, deductions, TDS, due-date and filing details require independent review.', 'Not an official return or filing-ready calculation.']}
