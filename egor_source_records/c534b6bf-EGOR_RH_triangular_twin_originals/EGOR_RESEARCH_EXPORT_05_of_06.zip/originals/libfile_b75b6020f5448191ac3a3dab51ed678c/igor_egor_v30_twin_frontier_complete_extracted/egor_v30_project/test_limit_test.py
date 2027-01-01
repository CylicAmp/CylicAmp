"""Regression tests for Egor's bounded limit-test harness."""
import unittest
from unittest.mock import patch

from limit_test import (_work, bound_scaling, memory_pressure,
                        resources, rss_bytes, skill_suite, worker_scaling)


class LimitTests(unittest.TestCase):
    def test_worker_function_deterministic(self):
        self.assertEqual(_work((3, 100)), sum((i * 4) % 7 for i in range(100)))

    def test_workload_spawn_one_worker(self):
        r = worker_scaling(1, 4, 500, 1)
        self.assertEqual(r['best_measured_workers'], 1)
        self.assertTrue(r['settings'][0]['output_equal_to_reference'])

    def test_bounds_exact_oracle(self):
        r = bound_scaling(10_000)
        self.assertEqual(r['measurements'][0]['hits'], 0)
        self.assertEqual(r['measurements'][0]['expected_hits'], 0)

    def test_memory_zero_is_safe(self):
        r = memory_pressure(0, resources())
        self.assertEqual(r['allocation_mebibytes'], 0)
        self.assertEqual(r['measurements'], [])

    def test_skill_suite_oracle(self):
        r = skill_suite(100)
        self.assertEqual((r['passed'], r['total']), (5, 5))
        self.assertTrue(all(t['canonical_equal'] for t in r['tasks']))


if __name__ == '__main__':
    unittest.main()
