"""API smoke tests run when the optional API test dependencies are installed."""
import unittest
try:
    from fastapi.testclient import TestClient
    from apps.api.main import app
except ImportError:
    TestClient = None

INPUT = {'assessment_year':'2026-27','salary':'1500000','interest':'20000','deduction_80c':'150000','resident_under_60':True,'ordinary_income_only':True,'old_regime_legally_available':True}

@unittest.skipIf(TestClient is None, 'Install API and httpx dependencies')
class TestAPI(unittest.TestCase):
    def setUp(self): self.client = TestClient(app)
    def test_dashboard_and_assets(self):
        r = self.client.get('/')
        self.assertEqual(r.status_code, 200)
        self.assertIn("frame-ancestors 'none'", r.headers['content-security-policy'])
        self.assertEqual(self.client.get('/assets/app.js').status_code, 200)
    def test_estimate_and_evidence(self):
        r = self.client.post('/calculate', json=INPUT)
        self.assertEqual(r.json()['new']['total_tax_rounded'], '100620')
        r = self.client.post('/review', json={'tax_input':INPUT,'csv':'category,amount\nsalary,1500000\ninterest,20000\n','verified_rows':[2,3]})
        self.assertEqual(r.json()['readiness']['status'], 'review_required')
        self.assertFalse(r.json()['readiness']['uploadable'])
    def test_bad_request_and_size_limit(self):
        self.assertEqual(self.client.post('/review', json={'x':1}).status_code, 422)
        self.assertEqual(self.client.post('/calculate', content=b' ' * 1100001, headers={'content-type':'application/json'}).status_code, 413)
        huge_csv = 'category,amount\nsalary,' + ('1' * 140000)
        r = self.client.post('/review', json={'tax_input': INPUT, 'csv': huge_csv, 'verified_rows': []})
        self.assertEqual(r.status_code, 422)
