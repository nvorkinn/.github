import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))

import summarize_timings

REGRESSION = {"threshold": 0.2, "min_increase_s": 60, "baseline_days": 14, "current_runs": 3, "min_baseline_runs": 5}
TESTS = ".github/workflows/tests.yml"


def sample(day, duration, conclusion="success", jobs=None, run_id=None):
    return {
        "id": run_id or day,
        "event": "pull_request",
        "conclusion": conclusion,
        "run_attempt": 1,
        "created_at": f"2026-11-{day:02d}T10:00:00Z",
        "duration_s": duration,
        "head_sha": f"s{day}",
        **({"jobs": jobs} if jobs else {}),
    }


def day_stats(runs, median_s, failures=0):
    return {"runs": runs, "successes": runs - failures, "failures": failures, "reruns": 0, "median_s": median_s}


def timings(contexts):
    return {
        "repo": "nvorkinn/x",
        "collected_at": "2026-11-23T12:00:00Z",
        "default_branch": "main",
        "workflows": {TESTS: {"id": 1, "name": "Tests", "category": "ci", "contexts": contexts}},
    }


class SummariseTest(unittest.TestCase):
    def test_flags_a_slower_latest_median_and_lists_slow_steps(self):
        job = {
            "name": "e2e",
            "duration_s": 600,
            "queue_s": 3,
            "steps": [{"name": "Install browsers", "duration_s": 120}, {"name": "Set up job", "duration_s": 1}],
        }
        recent = [sample(23, 900, conclusion="failure")] + [sample(day, 600, jobs=[job]) for day in (22, 21, 20)]
        recent += [sample(day, 300) for day in range(19, 9, -1)]
        daily = {f"2026-11-{day:02d}": day_stats(1, 300) for day in range(10, 20)}
        daily.update({f"2026-11-{day:02d}": day_stats(1, 600) for day in (20, 21, 22)})
        daily["2026-11-23"] = day_stats(1, None, failures=1)
        text = summarize_timings.summarise(timings({"pull_request": {"recent": recent, "daily": daily}}), REGRESSION)
        self.assertIn(
            "| Tests | `.github/workflows/tests.yml` | ci | pull_request | 14 | 1 | 5.0 | 10.0 | +100% (regression) |",
            text,
        )
        self.assertIn("  - median: . . . . . . . 5.0 5.0 5.0 5.0 5.0 5.0 5.0 5.0 5.0 5.0 10.0 10.0 10.0 -", text)
        self.assertIn("  - failed: . . . . . . . 0 0 0 0 0 0 0 0 0 0 0 0 0 1", text)
        self.assertIn("### Tests (pull_request, 3 successful runs)", text)
        self.assertIn("Slowest steps of e2e: Install browsers 2.0", text)
        self.assertNotIn("Set up job", text)

    def test_short_workflows_need_the_absolute_floor(self):
        recent = [sample(day, 9) for day in (22, 21, 20)] + [sample(day, 6) for day in range(19, 9, -1)]
        daily = {f"2026-11-{day:02d}": day_stats(1, 6) for day in range(10, 20)}
        text = summarize_timings.summarise(timings({"pull_request": {"recent": recent, "daily": daily}}), REGRESSION)
        self.assertIn("+50% |", text)
        self.assertNotIn("(regression)", text)

    def test_too_few_runs_and_empty(self):
        context = {"recent": [sample(10, 60)], "daily": {"2026-11-10": day_stats(1, 60)}}
        self.assertIn("too few runs", summarize_timings.summarise(timings({"push": context}), REGRESSION))
        empty = summarize_timings.summarise({"repo": "nvorkinn/y", "workflows": {}}, REGRESSION)
        self.assertIn("| none |", empty)
        self.assertIn("None.", empty)


if __name__ == "__main__":
    unittest.main()
