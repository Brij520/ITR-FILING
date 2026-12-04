import unittest
from packages.tax_engine.engine import calculate, Unsupported
from packages.document_parser.csv_import import parse_csv
from packages.reconciliation.core import reconcile
from packages.itr_validator.core import validate_worksheet

def case(**kw):
    d={'assessment_year':'2026-27','salary':'0','interest':'0','deduction_80c':'0','resident_under_60':True,'ordinary_income_only':True,'old_regime_legally_available':True}; d.update(kw); return d
class TestEngine(unittest.TestCase):
    def test_new_rebate_2026(self):
        self.assertEqual(calculate(case(salary='1275000'))['new']['total_tax_rounded'], '0')
    def test_new_marginal_relief(self):
        self.assertEqual(calculate(case(salary='1276000'))['new']['total_tax_rounded'], '1040')
    def test_2025_rebate(self):
        self.assertEqual(calculate(case(assessment_year='2025-26',salary='775000'))['new']['total_tax_rounded'], '0')
    def test_old_basic(self):
        self.assertEqual(calculate(case(salary='1050000'))['old']['total_tax_rounded'], '117000')
    def test_standard_once(self):
        self.assertEqual(calculate(case(salary='1500000'))['new']['salary_standard_deduction'], '75000')
    def test_forbidden_cases(self):
        for kw in ({'assessment_year':'2027-28'}, {'ordinary_income_only':False}, {'resident_under_60':False}, {'salary':'5000001'}):
            with self.subTest(kw=kw), self.assertRaises(ValueError): calculate(case(**kw))
    def test_bad_inputs(self):
        for kw in ({'salary':1.0},{'salary':'NaN'},{'deduction_80c':'150001'},{'resident_under_60':'yes'},{'extra':1}):
            with self.subTest(kw=kw), self.assertRaises(ValueError): calculate(case(**kw))
    def test_ineligible_old(self):
        self.assertIsNone(calculate(case(old_regime_legally_available=False))['old'])
    def test_csv_reconcile(self):
        entry=parse_csv('category,amount\nsalary,100\n','synthetic')[0]
        self.assertEqual(entry['row'],2); self.assertFalse(entry['verified'])
        self.assertEqual(validate_worksheet({},[reconcile('100','101')])['status'],'blocked')
    def test_monotonic_new(self):
        for year in ('2025-26','2026-27'):
            previous = 0
            for salary in range(0, 5000001, 10000):
                current = int(calculate(case(assessment_year=year,salary=str(salary)))['new']['total_tax_rounded'])
                self.assertGreaterEqual(current, previous); previous = current
if __name__ == '__main__': unittest.main()
