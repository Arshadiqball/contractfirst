import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import contractfirst

class ContractFirstTests(unittest.TestCase):
    def test_contract_then_implementation(self):
        events = []
        contractfirst.propose_contract(events, "add field id")
        contractfirst.implement(events, "api.py")
        self.assertEqual([event["kind"] for event in events], ["contract", "impl"])

    def test_implementation_first_rejected(self):
        with self.assertRaises(RuntimeError):
            contractfirst.implement([], "api.py")

    def test_second_implementation_needs_a_new_contract(self):
        events = []
        contractfirst.propose_contract(events, "add field id")
        contractfirst.implement(events, "api.py")
        with self.assertRaises(RuntimeError):
            contractfirst.implement(events, "api.py")

    def test_blank_diff_rejected(self):
        with self.assertRaises(ValueError):
            contractfirst.propose_contract([], " ")

if __name__ == "__main__":
    unittest.main()
