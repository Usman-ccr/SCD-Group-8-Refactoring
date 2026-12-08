"""Characterization (golden master) tests.

Each file in tests/golden/ is the exact console output of the ORIGINAL legacy
code for a seeded game. These tests must pass before and after every refactoring.
"""
import os
import unittest

from tests.golden_master import GOLDEN_DIR, SEEDS, play


class GoldenMasterTest(unittest.TestCase):
    def test_output_matches_legacy_behaviour_for_all_seeds(self):
        for seed in SEEDS:
            with self.subTest(seed=seed):
                with open(os.path.join(GOLDEN_DIR, "seed_%02d.txt" % seed)) as f:
                    self.assertEqual(f.read(), play(seed))


if __name__ == "__main__":
    unittest.main()
