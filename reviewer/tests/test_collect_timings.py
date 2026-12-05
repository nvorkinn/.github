import base64
import io
import json
import os
import random
import sys
import tempfile
import time
import unittest
import urllib.error
from datetime import UTC, datetime, timedelta
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))

import collect_timings as ct

NOW = datetime(2026, 11, 30, 12, 0, 0, tzinfo=UTC)
REPO = "nvorkinn/demo"
SETTINGS = {
    "retention_days": 21,
    "sample_runs": 5,
    "job_detail_runs": 2,
    "ignore_workflows": [".github/workflows/all-checks.yml", "dynamic/dependabot/*"],
}

TESTS = {"id": 1, "name": "Tests", "path": ".github/workflows/tests.yml", "state": "active"}
DEPLOY = {"id": 2, "name": "Deploy", "path": ".github/workflows/deploy.yml", "state": "active"}
NIGHTLY = {"id": 3, "name": "Nightly", "path": ".github/workflows/nightly.yml", "state": "active"}
ALL_CHECKS = {"id": 4, "name": "All checks", "path": ".github/workflows/all-checks.yml", "state": "active"}
DEPENDABOT = {"id": 5, "name": "Dependabot Updates", "path": "dynamic/dependabot/dependabot-updates", "state": "active"}
REPORT = {"id": 6, "name": "E2E reports", "path": ".github/workflows/e2e-report.yml", "state": "active"}
OLD = {"id": 7, "name": "Old", "path": ".github/workflows/old.yml", "state": "disabled_manually"}


def ts(dt):
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


def make_run(
    run_id,
    hours_ago,
    wf=TESTS,
    event="pull_request",
    conclusion="success",
    duration=600,
    attempt=1,
    branch="feature/x",
    status="completed",
    now=NOW,
):
    created = now - timedelta(hours=hours_ago)
    return {
        "id": run_id,
        "workflow_id": wf["id"],
        "name": wf["name"],
        "path": wf["path"],
        "event": event,
        "head_branch": branch,
        "head_sha": f"sha{run_id}",
        "run_attempt": attempt,
        "status": status,
        "conclusion": conclusion if status == "completed" else None,
        "created_at": ts(created),
        "run_started_at": ts(created),
        "updated_at": ts(created + timedelta(seconds=duration)),
    }


def make_job(run_id):
    return {
        "name": f"job-{run_id}",
        "conclusion": "success",
        "created_at": "2026-11-30T10:00:00Z",
        "started_at": "2026-11-30T10:00:04Z",
        "completed_at": "2026-11-30T10:05:04Z",
        "steps": [
            {
                "number": 2,
                "name": "test",
                "conclusion": "success",
                "started_at": "2026-11-30T10:00:14Z",
                "completed_at": "2026-11-30T10:05:00Z",
            },
            {
                "number": 1,
                "name": "checkout",
                "conclusion": "success",
                "started_at": "2026-11-30T10:00:04Z",
                "completed_at": "2026-11-30T10:00:14Z",
            },
        ],
    }


class FakeAPI:
    """Serves workflows, filtered workflow-run listings, jobs and file contents like the Actions API."""

    def __init__(self, workflows, runs, files=None, default_branch="main"):
        self.workflows = workflows
        self.runs = sorted(runs, key=lambda r: (r["created_at"], r["id"]), reverse=True)
        self.files = files or {}
        self.default_branch = default_branch
        self.calls = 0
        self.log = []

    def get(self, path, params=None):
        self.calls += 1
        params = dict(params or {})
        self.log.append((path, params))
        prefix = f"repos/{REPO}"
        if path == prefix:
            return {"default_branch": self.default_branch}
        if path == f"{prefix}/actions/workflows":
            return {"total_count": len(self.workflows), "workflows": self.workflows}
        if path.startswith(f"{prefix}/actions/workflows/") and path.endswith("/runs"):
            wf_id = int(path.split("/")[-2])
            runs = [r for r in self.runs if r["workflow_id"] == wf_id]
            if "created" in params:
                start, end = params["created"].split("..")
                runs = [r for r in runs if start <= r["created_at"] <= end]
            for key in ("event", "status"):
                if key in params:
                    runs = [r for r in runs if r[key] == params[key]]
            if "branch" in params:
                runs = [r for r in runs if r["head_branch"] == params["branch"]]
            page, per = params.get("page", 1), params["per_page"]
            visible = runs[: ct.SEARCH_CAP] if "created" in params else runs
            return {"total_count": len(runs), "workflow_runs": visible[(page - 1) * per : page * per]}
        if path.endswith("/jobs"):
            return {"total_count": 1, "jobs": [make_job(int(path.split("/")[-2]))]}
        if path.startswith(f"{prefix}/contents/"):
            name = path[len(f"{prefix}/contents/") :]
            if name not in self.files:
                raise urllib.error.HTTPError(path, 404, "Not Found", {}, io.BytesIO())
            return {"content": base64.b64encode(self.files[name].encode()).decode()}
        raise AssertionError(f"unexpected path {path}")

    def paths(self, suffix):
        return [p for p, _ in self.log if p.endswith(suffix)]

    def run_listings(self, wf):
        return [params for p, params in self.log if p == f"repos/{REPO}/actions/workflows/{wf['id']}/runs"]


def collect(api, existing=None, entry=None, settings=SETTINGS, now=NOW):
    return ct.collect_repo(api, entry or {"repo": REPO}, existing, settings, now)


def roundtrip(doc):
    return json.loads(json.dumps(doc))


class ClassifyTest(unittest.TestCase):
    def cls(self, path, name, events, push=False, overrides=None, followed=()):
        return ct.classify_workflow(path, name, set(events), push, overrides or {}, followed)

    def test_ci_release_other(self):
        self.assertEqual(self.cls(".github/workflows/tests.yml", "Tests", ["pull_request"]), "ci")
        self.assertEqual(self.cls(".github/workflows/lint.yml", "Lint", ["push"], push=True), "ci")
        self.assertEqual(self.cls(".github/workflows/lint.yml", "Lint", ["push"]), "other")
        self.assertEqual(self.cls(".github/workflows/build-image.yml", "Build", ["pull_request"]), "release")
        self.assertEqual(self.cls(".github/workflows/x.yml", "X", ["release"]), "release")
        self.assertEqual(self.cls(".github/workflows/nightly.yml", "Nightly", ["schedule"]), "other")
        self.assertEqual(self.cls("dynamic/pages/pages-build-deployment", "pages", ["dynamic"]), "other")
        # Word starts: "stage" is not "tag", "cdk" is not "cd".
        self.assertEqual(self.cls(".github/workflows/stage.yml", "cdk synth", ["pull_request"]), "ci")

    def test_follow_ups(self):
        path = ".github/workflows/e2e-images.yml"
        self.assertEqual(self.cls(path, "E2E reports", ["workflow_run"], followed={"ci"}), "ci")
        self.assertEqual(self.cls(path, "E2E reports", ["workflow_run"], followed={None}), "other")
        self.assertEqual(self.cls(path, "Deploy docs", ["workflow_run"], followed={"ci"}), "release")

    def test_overrides_win(self):
        path = ".github/workflows/deploy.yml"
        self.assertEqual(self.cls(path, "Deploy", ["push"], overrides={"ci": {path}}), "ci")
        self.assertEqual(
            self.cls(
                ".github/workflows/t.yml", "T", ["pull_request"], overrides={"release": {".github/workflows/t.yml"}}
            ),
            "release",
        )


class ShapeTest(unittest.TestCase):
    def test_run_and_job_shape(self):
        run = ct.shape_run(make_run(1, 2, duration=512))
        self.assertEqual(
            list(run), ["id", "event", "conclusion", "run_attempt", "created_at", "duration_s", "head_sha"]
        )
        self.assertEqual(run["duration_s"], 512)
        job = ct.shape_job(make_job(1))
        self.assertEqual((job["duration_s"], job["queue_s"]), (300, 4))
        self.assertEqual([(s["number"], s["duration_s"]) for s in job["steps"]], [(1, 10), (2, 286)])

    def test_daily_stats(self):
        runs = [
            ct.shape_run(r)
            for r in (
                make_run(1, 1, duration=100),
                make_run(2, 1, duration=300),
                make_run(3, 1, conclusion="failure"),
                make_run(4, 1, conclusion="cancelled", attempt=2),
                make_run(5, 1, conclusion="timed_out"),
            )
        ]
        self.assertEqual(ct.daily_stats(runs), {"runs": 5, "successes": 2, "failures": 2, "reruns": 1, "median_s": 200})
        self.assertIsNone(ct.daily_stats([ct.shape_run(make_run(1, 1, conclusion="failure"))])["median_s"])


class CollectTest(unittest.TestCase):
    def standard_runs(self):
        runs = [make_run(i, i * 3) for i in range(1, 13)]  # PRs, 3h apart
        runs += [make_run(100 + i, i * 30, wf=DEPLOY, event="push", branch="main") for i in range(1, 4)]
        runs += [make_run(200 + i, i * 24, wf=NIGHTLY, event="schedule", branch="main") for i in range(1, 3)]
        runs += [make_run(300 + i, i, wf=ALL_CHECKS, event="workflow_run", branch="main") for i in range(1, 9)]
        runs += [make_run(400, 2, wf=DEPENDABOT, event="dynamic", branch="main")]
        runs += [make_run(500, 24 * 30)]  # past retention
        runs += [make_run(600, 0.5, status="in_progress")]
        return runs

    def test_cold_collection(self):
        api = FakeAPI([TESTS, DEPLOY, NIGHTLY, ALL_CHECKS, DEPENDABOT, OLD], self.standard_runs())
        doc = collect(api)
        self.assertEqual(list(doc), ["repo", "collected_at", "default_branch", "workflows"])
        self.assertEqual(list(doc["workflows"]), [DEPLOY["path"], NIGHTLY["path"], TESTS["path"]])
        tests = doc["workflows"][TESTS["path"]]
        self.assertEqual((tests["id"], tests["name"], tests["category"]), (1, "Tests", "ci"))
        self.assertEqual(list(tests["contexts"]), ["pull_request"])
        recent = tests["contexts"]["pull_request"]["recent"]
        self.assertEqual([r["id"] for r in recent], [1, 2, 3, 4, 5])  # newest first, sample_runs of them
        self.assertEqual([r["id"] for r in recent if "jobs" in r], [1, 2])  # job_detail_runs successful ones
        daily = tests["contexts"]["pull_request"]["daily"]
        self.assertEqual(sum(d["runs"] for d in daily.values()), 12)  # the 30-day-old run is past retention
        self.assertEqual(daily["2026-11-30"], {"runs": 4, "successes": 4, "failures": 0, "reruns": 0, "median_s": 600})
        self.assertEqual(doc["workflows"][DEPLOY["path"]]["category"], "release")
        self.assertEqual(list(doc["workflows"][DEPLOY["path"]]["contexts"]), ["push"])
        self.assertEqual(doc["workflows"][NIGHTLY["path"]]["category"], "other")
        # Ignored and disabled workflows are never fetched.
        for wf in (ALL_CHECKS, DEPENDABOT, OLD):
            self.assertEqual(api.run_listings(wf), [])

    def test_next_night_is_incremental_and_carries_history(self):
        runs = self.standard_runs()
        first = roundtrip(collect(FakeAPI([TESTS, DEPLOY, NIGHTLY], runs)))
        later = NOW + timedelta(days=1)
        new_runs = [*runs, make_run(700, 2, now=later), make_run(701, 1, now=later, conclusion="failure")]
        # An API that no longer has the old runs proves days before the window are carried, not refetched.
        api = FakeAPI([TESTS, DEPLOY, NIGHTLY], [r for r in new_runs if r["created_at"] >= "2026-11-30"])
        second = collect(api, existing=first, now=later)
        listings = api.run_listings(TESTS)
        self.assertEqual(len(listings), 1)
        self.assertTrue(listings[0]["created"].startswith("2026-11-30T00:00:00Z.."))  # from yesterday on
        self.assertEqual(api.calls, 2 + 3 + 1)  # repo, workflows, one listing each, jobs for the one new success
        self.assertEqual(api.paths("/jobs"), [f"repos/{REPO}/actions/runs/700/jobs"])
        ctx = second["workflows"][TESTS["path"]]["contexts"]["pull_request"]
        self.assertEqual(ctx["daily"]["2026-12-01"]["failures"], 1)
        old_days = {
            d: s
            for d, s in first["workflows"][TESTS["path"]]["contexts"]["pull_request"]["daily"].items()
            if d < "2026-11-30"
        }
        self.assertTrue(old_days)
        for day, stats in old_days.items():
            self.assertEqual(ctx["daily"][day], stats)
        self.assertEqual([r["id"] for r in ctx["recent"]], [701, 700, 1, 2, 3])
        self.assertEqual([r["id"] for r in ctx["recent"] if "jobs" in r], [700, 1])

    def test_days_past_retention_drop_out(self):
        first = roundtrip(collect(FakeAPI([TESTS], [make_run(1, 24 * 20)])))
        self.assertIn("2026-11-10", first["workflows"][TESTS["path"]]["contexts"]["pull_request"]["daily"])
        second = collect(FakeAPI([TESTS], []), existing=first, now=NOW + timedelta(days=2))
        ctx = second["workflows"][TESTS["path"]]["contexts"]["pull_request"]
        self.assertEqual(ctx["daily"], {})
        self.assertEqual([r["id"] for r in ctx["recent"]], [1])  # the sample stays as the latest known run

    def test_quiet_workflow_is_topped_up_once(self):
        runs = [make_run(i, 24 * 25 + i, wf=DEPLOY, event="push", branch="main") for i in range(1, 9)]
        runs.append(make_run(50, 5, wf=DEPLOY, event="push", branch="main"))
        api = FakeAPI([DEPLOY], runs)
        doc = roundtrip(collect(api))
        ctx = doc["workflows"][DEPLOY["path"]]["contexts"]["push"]
        self.assertEqual([r["id"] for r in ctx["recent"]], [50, 1, 2, 3, 4])
        self.assertEqual(list(ctx["daily"]), ["2026-11-30"])
        self.assertEqual(
            api.run_listings(DEPLOY)[1],
            {"status": "completed", "per_page": 5, "exclude_pull_requests": "true", "event": "push", "branch": "main"},
        )
        api2 = FakeAPI([DEPLOY], runs)
        collect(api2, existing=doc, now=NOW + timedelta(hours=1))
        self.assertEqual(len(api2.run_listings(DEPLOY)), 1)

    def test_rerun_refetches_jobs(self):
        first = roundtrip(collect(FakeAPI([TESTS], [make_run(1, 30)])))
        api = FakeAPI([TESTS], [make_run(1, 30, attempt=2, duration=900)])
        second = collect(api, existing=first, now=NOW + timedelta(hours=1))
        run = second["workflows"][TESTS["path"]]["contexts"]["pull_request"]["recent"][0]
        self.assertEqual((run["run_attempt"], run["duration_s"]), (2, 900))
        self.assertEqual(api.paths("/jobs"), [f"repos/{REPO}/actions/runs/1/jobs"])

    def test_splits_listings_over_the_cap(self):
        runs = [make_run(i, i * 0.1) for i in range(1, 400)]
        with mock.patch.object(ct, "SEARCH_CAP", 50):
            doc = collect(FakeAPI([TESTS], runs), settings=dict(SETTINGS, sample_runs=500, job_detail_runs=0))
        ctx = doc["workflows"][TESTS["path"]]["contexts"]["pull_request"]
        self.assertEqual(len(ctx["recent"]), 399)
        self.assertEqual(sum(d["runs"] for d in ctx["daily"].values()), 399)

    def test_follow_up_category_comes_from_the_workflow_it_follows(self):
        files = {REPORT["path"]: "on:\n  workflow_run:\n    workflows: [Tests]\n    types: [completed]\n"}
        runs = [make_run(1, 2), make_run(2, 1.9, wf=REPORT, event="workflow_run", branch="main")]
        doc = collect(FakeAPI([TESTS, REPORT], runs, files))
        self.assertEqual(doc["workflows"][REPORT["path"]]["category"], "ci")
        files = {REPORT["path"]: "on:\n  workflow_run:\n    workflows: Nightly\n"}
        runs.append(make_run(3, 30, wf=NIGHTLY, event="schedule", branch="main"))
        doc = collect(FakeAPI([TESTS, REPORT, NIGHTLY], runs, files))
        self.assertEqual(doc["workflows"][REPORT["path"]]["category"], "other")
        doc = collect(FakeAPI([TESTS, REPORT], runs[:2], {}))  # unreadable file
        self.assertEqual(doc["workflows"][REPORT["path"]]["category"], "other")

    def test_repo_entry_overrides_and_ignores(self):
        runs = self.standard_runs()
        entry = {"repo": REPO, "ci_workflows": [DEPLOY["path"]], "ignore_workflows": [".github/workflows/night*"]}
        api = FakeAPI([TESTS, DEPLOY, NIGHTLY], runs)
        doc = collect(api, entry=entry)
        self.assertEqual(list(doc["workflows"]), [DEPLOY["path"], TESTS["path"]])
        self.assertEqual(doc["workflows"][DEPLOY["path"]]["category"], "ci")
        self.assertEqual(api.run_listings(NIGHTLY), [])

    def test_busy_repo_scales(self):
        rng = random.Random(1)
        runs = [
            make_run(
                i,
                rng.uniform(0, 24 * 20),
                event=rng.choice(["pull_request", "push", "schedule"]),
                branch=rng.choice(["main", "x"]),
                conclusion=rng.choice(["success", "failure"]),
                duration=rng.randrange(60, 900),
            )
            for i in range(1, 20001)
        ]
        started = time.monotonic()
        doc = collect(FakeAPI([TESTS], runs), settings=dict(SETTINGS, sample_runs=40, job_detail_runs=20))
        self.assertLess(time.monotonic() - started, 5.0)
        contexts = doc["workflows"][TESTS["path"]]["contexts"]
        self.assertEqual(sum(d["runs"] for c in contexts.values() for d in c["daily"].values()), 20000)


class MainTest(unittest.TestCase):
    def test_writes_deterministic_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg, repos, out = (os.path.join(tmp, name) for name in ("config.yml", "repos.yml", "timings"))
            with open(cfg, "w") as fh:
                fh.write("timings:\n  retention_days: 21\n  sample_runs: 5\n  job_detail_runs: 1\n")
            with open(repos, "w") as fh:
                fh.write(f"repos:\n  - repo: {REPO}\n  - repo: nvorkinn/other\n")
            runs = [make_run(1, 3), make_run(2, 2, wf=DEPLOY, event="push", branch="main")]
            argv = ["--config", cfg, "--repos", repos, "--out-dir", out, "--repo", REPO]
            texts = []
            for _ in range(2):
                self.assertEqual(ct.main(argv, api=FakeAPI([TESTS, DEPLOY], runs), now=NOW), 0)
                with open(os.path.join(out, "demo.json")) as fh:
                    texts.append(fh.read())
            self.assertEqual(texts[0], texts[1])
            self.assertEqual(json.loads(texts[0])["repo"], REPO)
            self.assertEqual(sorted(os.listdir(out)), ["demo.json"])


if __name__ == "__main__":
    unittest.main()
