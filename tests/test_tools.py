"""Stdlib unittests for tools/economics.py and tools/validate_package.py.

Run: python3 -m unittest discover -s tests -v
"""
import copy
import json
import os
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import economics  # noqa: E402
import validate_package  # noqa: E402

EXAMPLES = [
    os.path.join(ROOT, "examples", "01-the-cane-at-the-crossing"),
    os.path.join(ROOT, "examples", "02-the-last-bus-stop"),
]


class TestEconomics(unittest.TestCase):
    def test_earnings_one_million_views(self):
        self.assertAlmostEqual(economics.earnings(1_000_000, 0.07), 70.0)
        self.assertAlmostEqual(economics.earnings(1_000_000, 0.20), 200.0)
        self.assertAlmostEqual(economics.earnings(1_000_000, 0.328), 328.0)

    def test_views_needed_for_reel_claim(self):
        # $61,866/mo at measured RPM bands (research.md 3.1)
        self.assertAlmostEqual(economics.views_needed(61866, 0.328) / 1e6, 188.6, places=1)
        self.assertAlmostEqual(economics.views_needed(61866, 0.20) / 1e6, 309.3, places=1)
        self.assertAlmostEqual(economics.views_needed(61866, 0.07) / 1e6, 883.8, places=1)

    def test_111m_video_total_not_monthly(self):
        self.assertAlmostEqual(economics.earnings(111_000_000, 0.328), 36408.0)

    def test_videos_per_plan(self):
        self.assertEqual(economics.videos_per_plan(200, 84), 2)    # Starter
        self.assertEqual(economics.videos_per_plan(500, 84), 5)    # Pro
        self.assertEqual(economics.videos_per_plan(1000, 84), 11)  # Creator

    def test_daily_cadence_exceeds_top_plan(self):
        self.assertGreater(90 * 84, 1000)  # "a few every day" vs Creator credits

    def test_cost_and_break_even(self):
        cost = economics.cost_per_video(49, 1000, 84)  # Creator annual
        self.assertAlmostEqual(cost, 49 / 11)
        self.assertAlmostEqual(economics.break_even_views(cost, 0.20),
                               cost / 0.20 * 1000)

    def test_invalid_inputs_raise(self):
        with self.assertRaises(ValueError):
            economics.views_needed(100, 0)
        with self.assertRaises(ValueError):
            economics.videos_per_plan(200, 0)

    def test_cli_runs(self):
        self.assertEqual(economics.main(["--views", "2000000", "--target", "1000"]), 0)


class TestValidatePackage(unittest.TestCase):
    def test_examples_pass(self):
        for ex in EXAMPLES:
            self.assertEqual(validate_package.validate(ex), [], ex)

    def _mutated(self, mutate):
        tmp = tempfile.mkdtemp()
        dst = os.path.join(tmp, "pkg")
        shutil.copytree(EXAMPLES[0], dst)
        with open(os.path.join(dst, "package.json")) as f:
            pkg = json.load(f)
        mutate(pkg)
        with open(os.path.join(dst, "package.json"), "w") as f:
            json.dump(pkg, f)
        self.addCleanup(shutil.rmtree, tmp, True)
        return dst

    def test_missing_disclosure_fails(self):
        dst = self._mutated(lambda p: p.update(disclosure_altered_content=False))
        self.assertTrue(any("disclosure" in e for e in validate_package.validate(dst)))

    def test_reused_footage_fails(self):
        dst = self._mutated(lambda p: p.update(reused_footage=True))
        self.assertTrue(any("reused" in e for e in validate_package.validate(dst)))

    def test_framed_as_true_fails(self):
        dst = self._mutated(lambda p: p.update(framed_as_true=True))
        self.assertTrue(any("framed_as_true" in e for e in validate_package.validate(dst)))

    def test_long_hook_fails(self):
        dst = self._mutated(lambda p: p.update(hook_text="one two three four five six seven"))
        self.assertTrue(any("hook_text" in e for e in validate_package.validate(dst)))

    def test_word_count_mismatch_fails(self):
        dst = self._mutated(lambda p: p.update(word_count=300))
        self.assertTrue(any("word_count" in e for e in validate_package.validate(dst)))

    def test_duration_out_of_range_fails(self):
        dst = self._mutated(lambda p: p.update(duration_seconds=90, word_count=225))
        self.assertTrue(any("duration" in e for e in validate_package.validate(dst)))

    def test_credit_cap_fails(self):
        dst = self._mutated(lambda p: p.update(credits_estimate=500))
        self.assertTrue(any("cap" in e for e in validate_package.validate(dst)))

    def test_unchecked_qc_item_fails(self):
        def mut(p):
            p["checklist"] = copy.deepcopy(p["checklist"])
            p["checklist"]["payoff_shown"] = False
        dst = self._mutated(mut)
        self.assertTrue(any("payoff_shown" in e for e in validate_package.validate(dst)))

    def test_missing_file_fails(self):
        tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, tmp, True)
        self.assertTrue(validate_package.validate(tmp))

    def test_cli_exit_codes(self):
        self.assertEqual(validate_package.main(EXAMPLES), 0)
        self.assertEqual(validate_package.main(["/nonexistent-pkg"]), 1)


if __name__ == "__main__":
    unittest.main()
