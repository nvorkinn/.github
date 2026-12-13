import copy
import datetime
import io
import json
import os
import statistics
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from typing import ClassVar

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))

import pick_target
import state

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
CONFIG = pick_target.load_yaml(os.path.join(ROOT, "reviewer", "config.yml"))
NOW = datetime.datetime(2026, 12, 1, 3, 17, tzinfo=datetime.UTC)
MAX_MIX = "nvor-labs/the-max-mix"
MEDIA = "nvorkinn/media-stack"
REPOS = [{"repo": MAX_MIX}, {"repo": MEDIA}]
TESTS = "tests-and-checks"
RELEASES = "releases-and-deployment"


def ago(days):
    return state.format_time(NOW - datetime.timedelta(days=days))


def reviewed(*cells):
    """cells: (repo, theme, days ago)."""
    return {
        "cells": {state.cell_key(repo, theme): {"last_reviewed": ago(days)} for repo, theme, days in cells},
        "checkpoint": None,
    }


def run(days_ago, duration, path=".github/workflows/tests.yml", category="ci", conclusion="success"):
    return {
        "id": int(days_ago * 1000),
        "workflow": os.path.basename(path),
        "path": path,
        "status": "completed",
        "conclusion": conclusion,
        "created_at": ago(days_ago),
        "duration_s": duration,
        "category": category,
    }


def slowed(path=".github/workflows/tests.yml", category="ci", fast=200, slow=300, slow_days=(1, 0.5, 0.1)):
    return [run(days, fast, path, category) for days in range(2, 10)] + [
        run(days, slow, path, category) for days in slow_days
    ]


def sampled(repo, runs):
    """The timings file collect_timings writes, for `runs` (all pull_request runs, recent enough to be sampled)."""
    workflows = {}
    for entry in runs:
        workflow = workflows.setdefault(
            entry["path"],
            {
                "name": entry["workflow"],
                "category": entry["category"],
                "contexts": {"pull_request": {"recent": [], "daily": {}}},
            },
        )
        context = workflow["contexts"]["pull_request"]
        context["recent"].append({key: entry[key] for key in ("id", "conclusion", "created_at", "duration_s")})
        day = context["daily"].setdefault(entry["created_at"][:10], {"runs": 0, "successes": 0, "durations": []})
        day["runs"] += 1
        if entry["conclusion"] == "success":
            day["successes"] += 1
            day["durations"].append(entry["duration_s"])
    for workflow in workflows.values():
        context = workflow["contexts"]["pull_request"]
        context["recent"].sort(key=lambda entry: entry["created_at"], reverse=True)
        for day in context["daily"].values():
            durations = day.pop("durations")
            day["median_s"] = statistics.median(durations) if durations else None
    return {"repo": repo, "workflows": workflows}


class ContextRegressionTest(unittest.TestCase):
    SETTINGS: ClassVar[dict] = {
        "threshold": 0.2,
        "min_increase_s": 60,
        "baseline_days": 14,
        "current_runs": 3,
        "min_baseline_runs": 5,
    }

    def context(self, daily, current=(300, 300, 300)):
        recent = [
            {"id": i, "conclusion": "success", "created_at": ago(0.1 * (i + 1)), "duration_s": duration}
            for i, duration in enumerate(current)
        ]
        return {"recent": recent, "daily": {ago(days)[:10]: stats for days, stats in daily.items()}}

    def stats(self, successes, median_s):
        return {"runs": successes, "successes": successes, "failures": 0, "reruns": 0, "median_s": median_s}

    def test_baseline_is_weighted_by_successes_per_day(self):
        # Nine fast runs on one day outweigh one slow day: baseline 200 s, not the 250 s mean of the medians.
        measured = pick_target.context_regression(
            self.context({3: self.stats(9, 200), 4: self.stats(1, 300)}), self.SETTINGS, NOW
        )
        self.assertEqual(measured["baseline_s"], 200)
        self.assertTrue(measured["regressed"])

    def test_baseline_stops_before_the_slow_runs_and_needs_enough_runs(self):
        # Today's daily median includes the slow runs themselves; it must not count.
        measured = pick_target.context_regression(
            self.context({0: self.stats(20, 300), 2: self.stats(3, 200)}), self.SETTINGS, NOW
        )
        self.assertIsNone(measured)  # only 3 baseline runs
        too_old = self.context({20: self.stats(9, 200)})
        self.assertIsNone(pick_target.context_regression(too_old, self.SETTINGS, NOW))

    def test_contexts_are_measured_separately(self):
        timings = {
            "workflows": {
                ".github/workflows/tests.yml": {
                    "name": "Tests",
                    "category": "ci",
                    "contexts": {
                        "pull_request": self.context({3: self.stats(9, 300)}),
                        "push": self.context({3: self.stats(9, 200)}),
                    },
                }
            }
        }
        found = pick_target.find_regressions(timings, {}, self.SETTINGS, NOW)
        self.assertEqual([(r["context"], r["baseline_s"]) for r in found], [("push", 200)])

    def test_baseline_starts_the_day_after_the_review(self):
        # Fast runs 3 and 4 days ago, reviewed 3 days ago: the review's own day doesn't count, so no baseline is left.
        context = self.context({3: self.stats(9, 200), 4: self.stats(9, 200)})
        self.assertIsNotNone(pick_target.context_regression(context, self.SETTINGS, NOW))
        reviewed_at = NOW - datetime.timedelta(days=3)
        self.assertIsNone(pick_target.context_regression(context, self.SETTINGS, NOW, reviewed_at))


class PickTest(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.dir = self.directory.name
        self.config = copy.deepcopy(CONFIG)
        # The tests enable other themes themselves, whatever the live config enables.
        for name, theme in self.config["themes"].items():
            theme["enabled"] = name == TESTS
        self.activity_calls = []

    def tearDown(self):
        self.directory.cleanup()

    def activity(self, counts):
        def fetch(repo, since):
            self.activity_calls.append((repo, since))
            return counts.get(repo, 0)

        return fetch

    def write_timings(self, repo, runs):
        os.makedirs(os.path.join(self.dir, "timings"), exist_ok=True)
        with open(os.path.join(self.dir, "timings", f"{state.repo_name(repo)}.json"), "w") as handle:
            json.dump(sampled(repo, runs), handle)

    def pick(self, current, excluded=(), counts=None, repos=REPOS):
        return pick_target.pick(
            self.config, repos, current, self.dir, excluded, activity=self.activity(counts or {}), now=NOW
        )

    def test_empty_state_picks_first_never_reviewed_without_api_calls(self):
        result = self.pick(state.empty_state())
        self.assertEqual((result["repo"], result["theme"], result["reason"]), (MAX_MIX, TESTS, "never-reviewed"))
        self.assertEqual(self.activity_calls, [])

    def test_only_enabled_themes(self):
        result = self.pick(reviewed((MAX_MIX, TESTS, 1), (MEDIA, TESTS, 1)))
        self.assertIsNone(result["repo"])
        self.config["themes"][RELEASES]["enabled"] = True
        result = self.pick(reviewed((MAX_MIX, TESTS, 1), (MEDIA, TESTS, 1)))
        self.assertEqual((result["repo"], result["theme"]), (MAX_MIX, RELEASES))

    def test_checkpoint_comes_first(self):
        current = state.checkpoint(reviewed((MAX_MIX, TESTS, 30)), MEDIA, TESTS, "half", when=NOW)
        self.write_timings(MAX_MIX, slowed())
        result = self.pick(current)
        self.assertEqual((result["repo"], result["theme"], result["reason"]), (MEDIA, TESTS, "checkpoint"))

    def test_checkpoint_resumes_under_the_new_owner_after_a_move(self):
        current = state.checkpoint(state.empty_state(), "nvorkinn/the-max-mix", TESTS, "half", when=NOW)
        result = self.pick(current)
        self.assertEqual((result["repo"], result["theme"], result["reason"]), (MAX_MIX, TESTS, "checkpoint"))

    def test_checkpoint_on_excluded_or_disabled_cell_is_ignored(self):
        current = state.checkpoint(state.empty_state(), MEDIA, TESTS, "half", when=NOW)
        self.assertEqual(self.pick(current, excluded=[f"{MEDIA}:{TESTS}"])["reason"], "never-reviewed")
        current = state.checkpoint(state.empty_state(), MEDIA, RELEASES, "half", when=NOW)
        self.assertEqual(self.pick(current)["reason"], "never-reviewed")

    def test_regression_jumps_the_queue(self):
        self.write_timings(MEDIA, slowed())
        result = self.pick(reviewed((MAX_MIX, TESTS, 3), (MEDIA, TESTS, 10)))
        self.assertEqual((result["repo"], result["theme"], result["reason"]), (MEDIA, TESTS, "regression"))
        self.assertAlmostEqual(result["score"], 0.5)
        self.assertIn("tests.yml", result["details"])

    def test_regression_beats_never_reviewed(self):
        self.write_timings(MEDIA, slowed())
        self.assertEqual(self.pick(state.empty_state())["repo"], MEDIA)

    def test_regression_already_reviewed_since_it_slowed_is_ignored(self):
        self.write_timings(MEDIA, slowed())
        result = self.pick(reviewed((MAX_MIX, TESTS, 3), (MEDIA, TESTS, 0.05)))
        self.assertNotEqual(result.get("reason"), "regression")

    def test_review_resets_the_baseline(self):
        # Slowed 4 days ago and reviewed then; every run since is as slow, so it is the new normal.
        after_review = [run(days, 300) for days in (3, 2.8, 2, 1.8, 1.5)]
        self.write_timings(MEDIA, slowed(slow_days=(0.5, 0.3, 0.1)) + after_review)
        current = reviewed((MAX_MIX, TESTS, 3), (MEDIA, TESTS, 4))
        self.assertNotEqual(self.pick(current)["reason"], "regression")
        # Slower again than the runs since the review: reviewed again.
        self.write_timings(MEDIA, slowed(slow=450, slow_days=(0.5, 0.3, 0.1)) + after_review)
        result = self.pick(current)
        self.assertEqual((result["repo"], result["theme"], result["reason"]), (MEDIA, TESTS, "regression"))

    def test_review_needs_enough_runs_after_it_for_a_new_baseline(self):
        # Reviewed 2 days ago, with only 2 runs since before the current ones: nothing to compare with yet.
        self.write_timings(MEDIA, slowed(slow=450, slow_days=(0.5, 0.3, 0.1)) + [run(d, 300) for d in (1.8, 1.5)])
        current = reviewed((MAX_MIX, TESTS, 3), (MEDIA, TESTS, 2))
        self.assertNotEqual(self.pick(current)["reason"], "regression")

    def test_small_slowdown_failures_and_thin_baseline_are_not_regressions(self):
        self.write_timings(MEDIA, slowed(slow=230))
        self.assertNotEqual(self.pick(reviewed((MAX_MIX, TESTS, 3), (MEDIA, TESTS, 10)))["reason"], "regression")
        runs = slowed()
        for entry in runs[-3:]:
            entry["conclusion"] = "failure"
        self.write_timings(MEDIA, runs)
        self.assertNotEqual(self.pick(reviewed((MAX_MIX, TESTS, 3), (MEDIA, TESTS, 10)))["reason"], "regression")
        # Baseline runs older than baseline_days don't count.
        self.write_timings(MEDIA, [run(days, 200) for days in range(15, 25)] + [run(d, 300) for d in (1, 0.5, 0.1)])
        self.assertNotEqual(self.pick(reviewed((MAX_MIX, TESTS, 3), (MEDIA, TESTS, 10)))["reason"], "regression")

    def test_short_workflow_needs_min_increase(self):
        # +50% but only 3 s slower: under min_increase_s.
        self.write_timings(MEDIA, slowed(fast=6, slow=9))
        current = reviewed((MAX_MIX, TESTS, 3), (MEDIA, TESTS, 10))
        self.assertNotEqual(self.pick(current)["reason"], "regression")
        self.config["scoring"]["regression"]["min_increase_s"] = 3
        self.assertEqual(self.pick(current)["reason"], "regression")

    def test_release_regression_needs_its_theme_enabled(self):
        self.write_timings(MEDIA, slowed(path=".github/workflows/deploy.yml", category="release"))
        current = reviewed((MAX_MIX, TESTS, 3), (MEDIA, TESTS, 10), (MAX_MIX, RELEASES, 3), (MEDIA, RELEASES, 10))
        self.assertNotEqual(self.pick(current)["reason"], "regression")
        self.config["themes"][RELEASES]["enabled"] = True
        result = self.pick(current)
        self.assertEqual((result["repo"], result["theme"], result["reason"]), (MEDIA, RELEASES, "regression"))

    def test_repo_override_reclassifies_workflow(self):
        self.config["themes"][RELEASES]["enabled"] = True
        self.write_timings(MEDIA, slowed(path=".github/workflows/deploy.yml", category="other"))
        current = reviewed((MAX_MIX, TESTS, 3), (MEDIA, TESTS, 10), (MAX_MIX, RELEASES, 3), (MEDIA, RELEASES, 10))
        self.assertNotEqual(self.pick(current)["reason"], "regression")
        repos = [{"repo": MAX_MIX}, {"repo": MEDIA, "release_workflows": [".github/workflows/deploy.yml"]}]
        result = self.pick(current, repos=repos)
        self.assertEqual((result["theme"], result["reason"]), (RELEASES, "regression"))

    def test_score_weights_days_by_activity(self):
        # the-max-mix: 10 days x min(3, 1 + 5/10) = 15; media-stack: 8 days x min(3, 1 + 50/10) = 24.
        result = self.pick(reviewed((MAX_MIX, TESTS, 10), (MEDIA, TESTS, 8)), counts={MAX_MIX: 5, MEDIA: 50})
        self.assertEqual((result["repo"], result["reason"]), (MEDIA, "score"))
        self.assertAlmostEqual(result["score"], 24)
        self.assertEqual({call[0] for call in self.activity_calls}, {MAX_MIX, MEDIA})
        self.assertEqual(self.activity_calls[0][1], NOW - datetime.timedelta(days=14))

    def test_nothing_above_min_score(self):
        result = self.pick(reviewed((MAX_MIX, TESTS, 2), (MEDIA, TESTS, 2)), counts={MAX_MIX: 100})
        self.assertEqual(result["repo"], None)

    def test_exclude(self):
        result = self.pick(state.empty_state(), excluded=[f"{MAX_MIX}:{TESTS}"])
        self.assertEqual(result["repo"], MEDIA)
        self.assertIsNone(self.pick(state.empty_state(), excluded=[f"{MAX_MIX}:{TESTS}", f"{MEDIA}:{TESTS}"])["repo"])

    def test_cli_prints_json_and_writes_github_output(self):
        output_file = os.path.join(self.dir, "github_output")
        config = os.path.join(ROOT, "reviewer", "config.yml")
        repos = os.path.join(ROOT, "reviewer", "repos.yml")
        os.environ["GITHUB_OUTPUT"] = output_file
        try:
            stdout = io.StringIO()
            with redirect_stdout(stdout):
                pick_target.main(
                    ["--config", config, "--repos", repos, "--state-dir", self.dir], activity=self.activity({}), now=NOW
                )
        finally:
            del os.environ["GITHUB_OUTPUT"]
        self.assertEqual(json.loads(stdout.getvalue())["repo"], MAX_MIX)
        with open(output_file) as handle:
            self.assertEqual(handle.read(), f"repo={MAX_MIX}\ntheme={TESTS}\nreason=never-reviewed\n")


class GitHubActivityTest(unittest.TestCase):
    def test_counts_commits_and_recently_updated_pulls(self):
        since = NOW - datetime.timedelta(days=14)
        responses = {
            "repos/o/r": {"default_branch": "main"},
            "repos/o/r/commits": [{"sha": str(n)} for n in range(3)],
            "repos/o/r/pulls": [{"updated_at": ago(1)}, {"updated_at": ago(13)}, {"updated_at": ago(20)}],
        }
        calls = []

        class Fake(pick_target.GitHub):
            def get(self, path, params=None):
                calls.append((path, params))
                return responses[path]

        self.assertEqual(Fake(token="x").activity("o/r", since), 5)
        commits_params = next(params for path, params in calls if path == "repos/o/r/commits")
        self.assertEqual(commits_params["sha"], "main")
        self.assertEqual(commits_params["since"], state.format_time(since))


if __name__ == "__main__":
    unittest.main()
