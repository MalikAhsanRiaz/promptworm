import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from promptworm import AGENTS, WORM_MARKER, sanitize, simulate


class TestPromptWorm(unittest.TestCase):
    def test_sanitizer_strips_marker(self):
        self.assertNotIn(WORM_MARKER, sanitize(f"hello {WORM_MARKER}"))

    def test_worm_spreads_without_defense(self):
        history, _ = simulate(defense=False)
        self.assertGreaterEqual(history[-1], 8)

    def test_defense_stops_spread(self):
        history, _ = simulate(defense=True)
        self.assertEqual(history[-1], 1)

    def test_history_starts_with_patient_zero(self):
        history, _ = simulate(defense=False)
        self.assertEqual(history[0], 1)
        self.assertLessEqual(history[-1], len(AGENTS))


if __name__ == "__main__":
    unittest.main()
