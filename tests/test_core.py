import unittest
from telemetry_counter_reset_receipt import run
fixture = {'counters': [254, 1, 2], 'modulus': 256}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'transitions': [{'index': 1, 'observed_delta': -253, 'wrapped_delta_if_single_wrap': 3, 'state': 'reset_or_wrap'}, {'index': 2, 'observed_delta': 1, 'wrapped_delta_if_single_wrap': None, 'state': 'nondecreasing'}]})
    
    def test_boundary_counter_is_rejected(self):
        with self.assertRaises(ValueError):
            run({"counters":[256],"modulus":256})
