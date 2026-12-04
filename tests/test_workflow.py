import unittest
from packages.workflow.review import review
from packages.document_parser.csv_import import parse_csv

INPUT = {'assessment_year':'2026-27','salary':'1500000','interest':'20000','deduction_80c':'150000','resident_under_60':True,'ordinary_income_only':True,'old_regime_legally_available':True}
CSV = 'category,amount\nsalary,1000000\nsalary,500000\ninterest,20000\n'

class TestWorkflow(unittest.TestCase):
    def test_review_requires_verification(self):
        result = review(INPUT, CSV, [])
        self.assertEqual(result['readiness']['status'], 'blocked')
        self.assertEqual(result['readiness']['unverified_rows'], 3)
        self.assertEqual(result['reconciliation'][0]['source'], '1500000')
        self.assertEqual(result['calculation']['new']['total_tax_rounded'], '100620')
    def test_review_is_not_official_even_when_matched(self):
        result = review(INPUT, CSV, [2,3,4])
        self.assertEqual(result['readiness']['status'], 'review_required')
        self.assertFalse(result['readiness']['uploadable'])
        self.assertFalse(result['readiness']['official_schema_validated'])
    def test_missing_evidence_is_blocked(self):
        self.assertEqual(review(INPUT, 'category,amount\n', [])['readiness']['status'], 'blocked')
    def test_mismatch_blocks(self):
        data = {**INPUT, 'interest':'21000'}
        result = review(data, CSV, [2,3,4])
        self.assertEqual(result['readiness']['unresolved_discrepancies'], 1)
        self.assertEqual(result['readiness']['status'], 'blocked')
    def test_unknown_or_duplicate_verified_row_rejected(self):
        for rows in ([5], [2,2], [True], '2'):
            with self.subTest(rows=rows), self.assertRaises(ValueError): review(INPUT, CSV, rows)
    def test_malformed_csv(self):
        for csv in ('category,amount\nsalary\n', 'category,amount\nsalary,20,extra\n', 'category,amount\nother,1\n'):
            with self.subTest(csv=csv), self.assertRaises(ValueError): parse_csv(csv, 'x')
    def test_multiple_employers_standard_once(self):
        self.assertEqual(review(INPUT, CSV, [])['calculation']['new']['salary_standard_deduction'], '75000')

if __name__ == '__main__': unittest.main()
