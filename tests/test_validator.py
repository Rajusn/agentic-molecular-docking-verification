import json
import unittest
from pathlib import Path
from src.validator import validate
from src.fault_injection import inject
from src.evaluation import FAULTS, evaluate

BASE = json.loads((Path(__file__).resolve().parents[1] / 'data' / 'sample_configuration.json').read_text())

class TestPrototype(unittest.TestCase):
    def test_clean_configuration(self):
        self.assertEqual([], validate(BASE))

    def test_all_faults_flagged(self):
        for fault in FAULTS:
            with self.subTest(fault=fault):
                self.assertTrue(validate(inject(BASE, fault)))

    def test_unknown_fault(self):
        with self.assertRaises(ValueError):
            inject(BASE, 'unknown')

    def test_counts(self):
        result = evaluate(BASE)
        self.assertEqual(result['n_scenarios'], 6)
        self.assertEqual(result['status'], 'synthetic smoke test only')

if __name__ == '__main__':
    unittest.main()
