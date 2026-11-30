import io
import json
import os
import random
import sys
import tempfile
import time
import unittest
import urllib.error
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))

import collect_timings as ct  # noqa: E402

NOW = datetime(2026, 11, 30, 12, 0, 0, tzinfo=timezone.utc)
REPO = "nvorkinn/demo"


def ts(dt):
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


def make_run(run_id, hours_ago, path=".github/workflows/tests.yml", name="Tests",
             event="pull_request", status="completed", conclusion="success",
             duration=600, attempt=1, branch="feature/x", workflow_id=None):
    created = NOW - timedelta(hours=hours_ago)
    return {
        "id": run_id, "workflow_id": workflow_id or abs(hash(path)) % 10000,
        "name": name, "path": path, "event": event, "head_branch": branch,
        "head_sha": f"sha{run_id}", "run_attempt": attempt, "status": status,
        "conclusion": conclusion if status == "completed" else None,
        "created_at": ts(created), "run_started_at": ts(created),
        "updated_at": ts(created + timedelta(seconds=duration)),
    }


def make_job(run_id):
    return {
        "name": f"job-{run_id}", "conclusion": "success",
        "created_at": "2026-11-30T10:00:00Z", "started_at": "2026-11-30T10:00:04Z",
        "completed_at": "2026-11-30T10:05:04Z",
        "steps": [
            {"number": 2, "name": "test", "conclusion": "success",
             "started_at": "2026-11-30T10:00:14Z", "completed_at": "2026-11-30T10:05:00Z"},
            {"number": 1, "name": "checkout", "conclusion": "success",
             "started_at": "2026-11-30T10:00:04Z", "completed_at": "2026-11-30T10:00:14Z"},
        ],
    }


class FakeAPI:
    """Serves a fixed list of runs (newest first) like the Actions API."""

    def __init__(self, runs, default_branch="main"):
        self.runs = sorted(runs, key=lambda r: (r["created_at"], r["id"]), reverse=True)
        self.default_branch = default_branch
        self.calls = 0
        self.paths = []

    def get(self, path, params=None):
        self.calls += 1
        self.paths.append(path)
        params = params or {}
        if path == f"repos/{REPO}":
            return {"default_branch": self.default_branch}
        if path == f"repos/{REPO}/actions/runs":
            page, per = params["page"], params["per_page"]
            return {"total_count": len(self.runs),
                    "workflow_runs": self.runs[(page - 1) * per: page * per]}
        if path.endswith("/jobs"):
            run_id = int(path.split("/")[-2])
            return {"total_count": 1, "jobs": [make_job(run_id)]}
        if "/actions/runs/" in path:
            run_id = int(path.rsplit("/", 1)[-1])
            for r in self.runs:
                if r["id"] == run_id:
                    return r
            raise urllib.error.HTTPError(path, 404, "Not Found", {}, io.BytesIO())
        raise AssertionError(f"unexpected path {path}")

    def job_calls(self):
        return [p for p in self.paths if p.endswith("/jobs")]


def collect(api, existing=None, entry=None, retention=30, job_runs=20, now=NOW):
    return ct.collect_repo(api, entry or {"repo": REPO}, existing, retention, job_runs, now)


class ClassifyTest(unittest.TestCase):
    def cls(self, path, name, runs, overrides=None, followed=()):
        return ct.classify_workflow(path, name, runs, "main", overrides or {}, followed)

    def test_pull_request_is_ci(self):
        self.assertEqual(self.cls(".github/workflows/tests.yml", "Tests",
                                  [{"event": "pull_request"}]), "ci")

    def test_push_to_default_branch_is_ci(self):
        self.assertEqual(self.cls(".github/workflows/lint.yml", "Lint",
                                  [{"event": "push", "head_branch": "main"}]), "ci")

    def test_push_to_other_branch_only_is_other(self):
        self.assertEqual(self.cls(".github/workflows/lint.yml", "Lint",
                                  [{"event": "push", "head_branch": "dev"}]), "other")

    def test_release_words_win_over_ci_events(self):
        for path, name in [(".github/workflows/build-image.yml", "Build"),
                           (".github/workflows/x.yml", "Deploy to prod"),
                           (".github/workflows/pi-gen.yml", "Image"),
                           (".github/workflows/cd.yml", "CD")]:
            self.assertEqual(self.cls(path, name, [{"event": "pull_request"}]), "release", path)

    def test_release_event_is_release(self):
        self.assertEqual(self.cls(".github/workflows/x.yml", "X", [{"event": "release"}]),
                         "release")

    def test_word_boundaries(self):
        # "stage" must not match "tag", "cdk" must not match "cd".
        self.assertEqual(self.cls(".github/workflows/stage.yml", "cdk synth",
                                  [{"event": "pull_request"}]), "ci")

    def test_dynamic_and_schedule_are_other(self):
        self.assertEqual(self.cls("dynamic/dependabot/dependabot-updates", "Dependabot",
                                  [{"event": "dynamic"}]), "other")
        self.assertEqual(self.cls(".github/workflows/nightly.yml", "Nightly",
                                  [{"event": "schedule"}]), "other")

    def test_overrides_win(self):
        path = ".github/workflows/deploy.yml"
        self.assertEqual(self.cls(path, "Deploy", [{"event": "pull_request"}],
                                  {"ci": {path}}), "ci")
        self.assertEqual(self.cls(".github/workflows/t.yml", "T", [{"event": "pull_request"}],
                                  {"release": {".github/workflows/t.yml"}}), "release")


    def test_follow_up_workflows(self):
        follow = [{"event": "workflow_run"}]
        # Image/screenshot-ish words don't make a follow-up a release.
        self.assertEqual(self.cls(".github/workflows/e2e-images.yml", "E2E reports and screenshots",
                                  follow, followed={"ci"}), "ci")
        self.assertEqual(self.cls(".github/workflows/e2e-images.yml", "E2E reports",
                                  follow, followed={"other"}), "other")
        self.assertEqual(self.cls(".github/workflows/after.yml", "Deploy docs",
                                  follow, followed={"ci"}), "release")


class ShapeTest(unittest.TestCase):
    def test_run_duration_and_key_order(self):
        run = ct.shape_run(make_run(1, 2, duration=512))
        self.assertEqual(run["duration_s"], 512)
        self.assertEqual(list(run)[:3], ["id", "workflow_id", "workflow"])

    def test_incomplete_run_has_no_duration(self):
        self.assertIsNone(ct.shape_run(make_run(1, 2, status="in_progress"))["duration_s"])

    def test_job_shape(self):
        job = ct.shape_job(make_job(1))
        self.assertEqual(job["duration_s"], 300)
        self.assertEqual(job["queue_s"], 4)
        self.assertEqual([s["number"] for s in job["steps"]], [1, 2])
        self.assertEqual(job["steps"][0]["duration_s"], 10)


class CollectTest(unittest.TestCase):
    def test_retention_and_sorting(self):
        api = FakeAPI([make_run(3, 1), make_run(1, 24 * 40), make_run(2, 24 * 5)])
        doc = collect(api)
        self.assertEqual([r["id"] for r in doc["runs"]], [2, 3])
        self.assertEqual(doc["default_branch"], "main")
        self.assertEqual(doc["collected_at"], "2026-11-30T12:00:00Z")
        self.assertTrue(all(r["category"] == "ci" for r in doc["runs"]))

    def test_pagination_stops_at_cutoff(self):
        # 250 runs, one per hour; a 5-day window (runs 1..120) needs only 2 pages.
        runs = [make_run(i, i) for i in range(1, 251)]
        api = FakeAPI(runs)
        doc = collect(api, retention=5, job_runs=0)  # 5 days = 120 hours
        self.assertEqual(len(doc["runs"]), 120)
        self.assertEqual(api.paths.count(f"repos/{REPO}/actions/runs"), 2)

    def test_jobs_only_for_recent_runs_per_workflow(self):
        runs = [make_run(i, i) for i in range(1, 6)]
        runs += [make_run(100 + i, i, path=".github/workflows/deploy.yml", name="Deploy",
                          event="push", branch="main") for i in range(1, 4)]
        runs.append(make_run(200, 0.5, status="in_progress"))
        api = FakeAPI(runs)
        doc = collect(api, job_runs=2)
        with_jobs = sorted(r["id"] for r in doc["runs"] if "jobs" in r)
        self.assertEqual(with_jobs, [1, 2, 101, 102])
        cats = {r["id"]: r["category"] for r in doc["runs"]}
        self.assertEqual(cats[101], "release")
        self.assertEqual(cats[1], "ci")

    def test_incremental_run_makes_few_calls(self):
        runs = [make_run(i, i * 3) for i in range(1, 201)]
        api = FakeAPI(runs)
        first = collect(api)
        api2 = FakeAPI(runs)
        second = collect(api2, existing=json.loads(json.dumps(first)))
        self.assertEqual(first["runs"], second["runs"])
        self.assertEqual(api2.job_calls(), [])
        self.assertEqual(api2.calls, 2)  # repo + one page of runs

    def test_incremental_picks_up_new_and_finished_runs(self):
        old_running = make_run(1, 24 * 3, status="in_progress")
        api = FakeAPI([old_running, make_run(2, 24 * 2)])
        first = collect(api)
        self.assertNotIn("jobs", first["runs"][0])

        finished = dict(old_running, status="completed", conclusion="failure")
        api2 = FakeAPI([finished, make_run(2, 24 * 2), make_run(3, 1)])
        second = collect(api2, existing=first)
        by_id = {r["id"]: r for r in second["runs"]}
        self.assertEqual(by_id[1]["status"], "completed")
        self.assertIn("jobs", by_id[1])
        self.assertIn("jobs", by_id[3])
        self.assertIn(f"repos/{REPO}/actions/runs/1", api2.paths)
        self.assertEqual(sorted(api2.job_calls()),
                         [f"repos/{REPO}/actions/runs/1/jobs",
                          f"repos/{REPO}/actions/runs/3/jobs"])

    def test_rerun_refreshes_jobs(self):
        api = FakeAPI([make_run(1, 2)])
        first = collect(api)
        rerun = make_run(1, 2, attempt=2, duration=900)
        api2 = FakeAPI([rerun])
        second = collect(api2, existing=first)
        self.assertEqual(second["runs"][0]["run_attempt"], 2)
        self.assertEqual(api2.job_calls(), [f"repos/{REPO}/actions/runs/1/jobs"])

    def test_deleted_in_progress_run_is_dropped(self):
        api = FakeAPI([make_run(1, 24 * 3, status="queued"), make_run(2, 24)])
        first = collect(api)
        api2 = FakeAPI([make_run(2, 24)])
        second = collect(api2, existing=first)
        self.assertEqual([r["id"] for r in second["runs"]], [2])

    def test_workflow_run_follow_up_inherits_ci(self):
        tests = make_run(1, 3, duration=600)
        report = make_run(2, 3, path=".github/workflows/e2e-report.yml",
                          name="E2E reports and screenshots", event="workflow_run")
        # A PR-triggered follow-up runs on the default branch's head_sha.
        report["head_sha"] = "default-branch-sha"
        report["created_at"] = tests["updated_at"]
        nightly = make_run(3, 5, path=".github/workflows/nightly.yml", name="Nightly",
                           event="schedule")
        orphan = make_run(4, 4, path=".github/workflows/notify.yml", name="Notify image",
                          event="workflow_run")
        orphan["head_sha"] = nightly["head_sha"]
        doc = collect(FakeAPI([tests, report, nightly, orphan]))
        cats = {r["id"]: r["category"] for r in doc["runs"]}
        self.assertEqual(cats, {1: "ci", 2: "ci", 3: "other", 4: "other"})

    def test_skipped_runs_are_kept(self):
        api = FakeAPI([make_run(1, 2, name="All checks", path=".github/workflows/all-checks.yml",
                                event="workflow_run", conclusion="skipped", duration=1)])
        run = collect(api)["runs"][0]
        self.assertEqual(run["conclusion"], "skipped")
        self.assertEqual(run["category"], "other")


def synthetic_runs(n, seed=1):
    """A busy repo: PR tests, image builds, schedules and workflow_run follow-ups.

    Follow-ups are created a few seconds after the run they follow. "All
    checks" runs carry the default branch's sha (the PR-sha-mismatch case);
    the E2E report runs carry the followed run's sha. Some follow-ups have
    nothing in the window. Timestamps collide often (one-second resolution).
    """
    rng = random.Random(seed)
    span = 30 * 24 * 3600
    workflows = [
        (".github/workflows/tests.yml", "Tests", "pull_request", 1),
        (".github/workflows/build-image.yml", "Build image", "push", 2),
        (".github/workflows/nightly.yml", "Nightly", "schedule", 3),
    ]
    runs, next_id = [], 1
    while len(runs) < n:
        path, name, event, wf_id = rng.choices(workflows, weights=[8, 2, 1])[0]
        start = NOW - timedelta(seconds=rng.randrange(span))
        duration = rng.randrange(1, 900)
        sha = f"sha{rng.randrange(n // 3)}"
        trigger = {
            "id": next_id, "workflow_id": wf_id, "name": name, "path": path,
            "event": event, "head_branch": "main" if event != "pull_request" else "pr",
            "head_sha": sha, "run_attempt": 1, "status": "completed",
            "conclusion": "success", "created_at": ts(start), "run_started_at": ts(start),
            "updated_at": ts(start + timedelta(seconds=duration)),
        }
        runs.append(trigger)
        next_id += 1
        for f_path, f_name, f_wf, same_sha in (
                (".github/workflows/all-checks.yml", "All checks", 10, False),
                (".github/workflows/e2e-report.yml", "E2E reports and screenshots", 11, True)):
            if rng.random() < 0.55:
                lag = rng.randrange(0, 200)  # sometimes outside the 2-minute window
                created = start + timedelta(seconds=duration + lag)
                runs.append({
                    "id": next_id, "workflow_id": f_wf, "name": f_name, "path": f_path,
                    "event": "workflow_run", "head_branch": "main",
                    "head_sha": sha if same_sha else "main-head", "run_attempt": 1,
                    "status": "completed", "conclusion": "skipped",
                    "created_at": ts(created), "run_started_at": ts(created),
                    "updated_at": ts(created + timedelta(seconds=5)),
                })
                next_id += 1
    return runs[:n]


def brute_force_followed(run, candidates):
    """Reference: the original O(n) scan per follow-up run (pre-index logic).

    ``candidates`` is [(finished_at, run)] for the categorised non-workflow_run
    runs, parsed once so the reference itself stays quick.
    """
    created = ct.parse_ts(run["created_at"])
    near = [r for finished, r in candidates
            if created - ct.FOLLOW_WINDOW <= finished <= created]
    if not near:
        return None
    return max(near, key=lambda r: (r.get("head_sha") == run.get("head_sha"),
                                    r["updated_at"], r["id"]))


class FollowIndexTest(unittest.TestCase):
    def test_matches_brute_force(self):
        runs = [ct.shape_run(r) for r in synthetic_runs(3000)]
        for r in runs:
            if r["event"] != "workflow_run":
                r["category"] = "ci" if r["event"] == "pull_request" else "release"
        index = ct.FollowIndex(runs)
        follow_ups = [r for r in runs if r["event"] == "workflow_run"]
        self.assertGreater(len(follow_ups), 1000)
        candidates = [(ct.parse_ts(r["updated_at"]), r) for r in runs
                      if r["event"] != "workflow_run"]
        misses = 0
        for run in follow_ups:
            expected = brute_force_followed(run, candidates)
            got = index.followed(run)
            self.assertIs(got, expected, run["id"])
            misses += expected is None
        self.assertGreater(misses, 0)  # the window-miss case is covered

    def test_twenty_thousand_runs_classify_fast(self):
        runs = synthetic_runs(20000)
        api = FakeAPI(runs)
        started = time.monotonic()
        doc = collect(api, job_runs=0)
        elapsed = time.monotonic() - started
        self.assertEqual(len(doc["runs"]), 20000)
        cats = {r["path"]: r["category"] for r in doc["runs"]}
        self.assertEqual(cats[".github/workflows/all-checks.yml"], "ci")
        self.assertEqual(cats[".github/workflows/e2e-report.yml"], "ci")
        self.assertLess(elapsed, 5.0)


class MainTest(unittest.TestCase):
    def test_writes_deterministic_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = os.path.join(tmp, "config.yml")
            repos = os.path.join(tmp, "repos.yml")
            out = os.path.join(tmp, "timings")
            with open(cfg, "w") as fh:
                fh.write("timings:\n  retention_days: 30\n  job_detail_runs_per_workflow: 1\n")
            with open(repos, "w") as fh:
                fh.write(f"repos:\n  - repo: {REPO}\n    ci_workflows: [.github/workflows/deploy.yml]\n"
                         "  - repo: nvorkinn/other\n")
            runs = [make_run(1, 3), make_run(2, 2, path=".github/workflows/deploy.yml",
                                             name="Deploy")]
            argv = ["--config", cfg, "--repos", repos, "--out-dir", out, "--repo", REPO]
            self.assertEqual(ct.main(argv, api=FakeAPI(runs), now=NOW), 0)
            path = os.path.join(out, "demo.json")
            with open(path) as fh:
                text1 = fh.read()
            self.assertEqual(ct.main(argv, api=FakeAPI(runs), now=NOW), 0)
            with open(path) as fh:
                text2 = fh.read()
            self.assertEqual(text1, text2)
            doc = json.loads(text1)
            self.assertEqual(doc["repo"], REPO)
            self.assertEqual({r["id"]: r["category"] for r in doc["runs"]}, {1: "ci", 2: "ci"})
            self.assertEqual(sorted(os.listdir(out)), ["demo.json"])


if __name__ == "__main__":
    unittest.main()
