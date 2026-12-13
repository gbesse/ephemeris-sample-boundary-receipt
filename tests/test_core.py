import unittest
from ephemeris_sample_boundary_receipt import run
fixture = {'ticks': [0, 4, 10], 'queries': [-1, 4, 7, 2], 'max_bracket_ticks': 4}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'queries': [{'tick': -1, 'kind': 'out_of_range'}, {'tick': 4, 'kind': 'exact'}, {'tick': 7, 'kind': 'wide_bracket', 'start': 4, 'end': 10}, {'tick': 2, 'kind': 'bracket', 'start': 0, 'end': 4}]})
    
    def test_duplicate_samples_are_rejected(self):
        with self.assertRaises(ValueError):
            run({"ticks":[1,1],"queries":[1],"max_bracket_ticks":2})
