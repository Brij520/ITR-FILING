"""In-memory evidence review. Never represents an official filing validation."""
from decimal import Decimal
from packages.document_parser.csv_import import parse_csv
from packages.reconciliation.core import reconcile
from packages.tax_engine.engine import calculate

CATEGORIES = ('salary', 'interest', 'deduction_80c')


def review(data, content, verified_rows):
    if not isinstance(content, str):
        raise ValueError('CSV must be text')
    if not isinstance(verified_rows, list) or any(type(i) is not int for i in verified_rows):
        raise ValueError('Verified rows must be a list of row numbers')
    result = calculate(data)
    rows = parse_csv(content, 'local-csv')
    row_numbers = {row['row'] for row in rows}
    if len(set(verified_rows)) != len(verified_rows) or not set(verified_rows).issubset(row_numbers):
        raise ValueError('Invalid verified row numbers')
    for row in rows:
        row['verified'] = row['row'] in verified_rows
    comparisons = []
    for category in CATEGORIES:
        entries = [row for row in rows if row['category'] == category]
        if entries:
            source = sum((Decimal(row['value']) for row in entries), Decimal(0))
            comparison = reconcile(str(source), data[category])
            comparisons.append({'category': category, **comparison})
    unverified = sum(not row['verified'] for row in rows)
    mismatches = sum(item['status'] != 'matched' for item in comparisons)
    return {
        'calculation': result,
        'evidence': rows,
        'reconciliation': comparisons,
        'readiness': {
            'status': 'blocked' if not rows or unverified or mismatches else 'review_required',
            'unverified_rows': unverified,
            'unresolved_discrepancies': mismatches,
            'official_schema_validated': False,
            'uploadable': False,
            'message': 'Internal review only. Missing sources, tax eligibility and official filing requirements are not validated.',
        },
    }
