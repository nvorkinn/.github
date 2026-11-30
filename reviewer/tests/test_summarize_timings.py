import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))

import summarize_timings  # noqa: E402

REGRESSION = {"threshold": 0.2, "min_increase_s": 60, "baseline_days": 14, "current_runs": 3, "min_baseline_runs": 5}


def run(day, duration, conclusion="success", jobs=None):
    return {"workflow": "Tests", "path": ".github/workflows/tests.yml", "event": "pull_request", "category": "ci",
            "conclusion": conclusion, "created_at": f"2026-11-{day:02d}T10:00:00Z", "duration_s": duration,
            **({"jobs": jobs} if jobs else {})}


class SummariseTest(unittest.TestCase):
    def test_flags_a_slower_latest_median_and_lists_slow_steps(self):
        job = {"name": "e2e", "duration_s": 600, "queue_s": 3,
               "steps": [{"name": "Install browsers", "duration_s": 120}, {"name": "Set up job", "duration_s": 1}]}
        runs = [run(day, 300) for day in range(10, 20)] + [run(day, 600, jobs=[job]) for day in (20, 21, 22)]
        runs.append(run(23, 900, conclusion="failure"))
        text = summarize_timings.summarise({"repo": "nvorkinn/x", "runs": runs}, REGRESSION)
        self.assertIn("| Tests | `.github/workflows/tests.yml` | ci | pull_request | 14 | 1 | 0 | 5.0 | 10.0 | "
                      "+100% (regression) |", text)
        self.assertIn("Slowest steps of e2e: Install browsers 2.0", text)
        self.assertNotIn("Set up job", text)

    def test_short_workflows_need_the_absolute_floor(self):
        runs = [run(day, 6) for day in range(10, 20)] + [run(day, 9) for day in (20, 21, 22)]
        text = summarize_timings.summarise({"repo": "nvorkinn/x", "runs": runs}, REGRESSION)
        self.assertIn("+50% |", text)
        self.assertNotIn("(regression)", text)

    def test_too_few_runs_and_empty(self):
        text = summarize_timings.summarise({"repo": "nvorkinn/x", "runs": [run(10, 60)]}, REGRESSION)
        self.assertIn("too few runs", text)
        self.assertIn("None.", summarize_timings.summarise({"repo": "nvorkinn/y", "runs": []}, REGRESSION))


if __name__ == "__main__":
    unittest.main()
