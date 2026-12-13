import datetime
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))

import state

WHEN = datetime.datetime(2026, 12, 1, 3, 40, tzinfo=datetime.UTC)
REPO = "nvorkinn/the-max-mix"


class StateTest(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.dir = self.directory.name

    def tearDown(self):
        self.directory.cleanup()

    def test_missing_state_is_empty(self):
        self.assertEqual(state.load(self.dir), {"cells": {}, "checkpoint": None})

    def test_complete_sets_last_reviewed_and_issue_and_clears_matching_checkpoint(self):
        current = state.checkpoint(state.empty_state(), REPO, "tests-and-checks", "half done", when=WHEN)
        state.complete(current, REPO, "tests-and-checks", issue=123, when=WHEN)
        self.assertEqual(
            current["cells"], {"the-max-mix/tests-and-checks": {"last_reviewed": "2026-12-01T03:40:00Z", "issue": 123}}
        )
        self.assertIsNone(current["checkpoint"])

    def test_complete_keeps_other_checkpoint_and_previous_issue(self):
        current = state.checkpoint(state.empty_state(), "nvorkinn/media-stack", "tests-and-checks", "x", when=WHEN)
        state.complete(current, REPO, "tests-and-checks", issue=5, when=WHEN)
        state.complete(current, REPO, "tests-and-checks", when=WHEN + datetime.timedelta(days=1))
        self.assertEqual(
            current["cells"]["the-max-mix/tests-and-checks"], {"last_reviewed": "2026-12-02T03:40:00Z", "issue": 5}
        )
        self.assertEqual(current["checkpoint"]["repo"], "nvorkinn/media-stack")

    def test_repeated_checkpoint_keeps_since(self):
        current = state.checkpoint(state.empty_state(), REPO, "tests-and-checks", "one", when=WHEN)
        state.checkpoint(current, REPO, "tests-and-checks", "two", when=WHEN + datetime.timedelta(days=1))
        self.assertEqual(
            current["checkpoint"],
            {"repo": REPO, "theme": "tests-and-checks", "since": "2026-12-01T03:40:00Z", "summary": "two"},
        )

    def test_checkpoint_follows_a_repository_to_a_new_owner(self):
        current = state.checkpoint(state.empty_state(), "nvorkinn/home-stack", "tests-and-checks", "one", when=WHEN)
        moved = "nvor-labs/home-stack"
        self.assertTrue(state.is_checkpoint_for(current["checkpoint"], moved, "tests-and-checks"))
        self.assertFalse(state.is_checkpoint_for(current["checkpoint"], moved, "releases-and-deployment"))
        state.checkpoint(current, moved, "tests-and-checks", "two", when=WHEN + datetime.timedelta(days=1))
        self.assertEqual(
            current["checkpoint"],
            {"repo": moved, "theme": "tests-and-checks", "since": "2026-12-01T03:40:00Z", "summary": "two"},
        )
        state.complete(current, moved, "tests-and-checks", when=WHEN)
        self.assertIsNone(current["checkpoint"])

    def test_cli_round_trip(self):
        summary = os.path.join(self.dir, "summary.md")
        with open(summary, "w") as handle:
            handle.write("Looked at tests.yml.\n")
        state.main(
            [
                "checkpoint",
                "--state-dir",
                self.dir,
                "--repo",
                REPO,
                "--theme",
                "tests-and-checks",
                "--summary-file",
                summary,
            ]
        )
        with open(os.path.join(self.dir, "state.json")) as handle:
            self.assertEqual(json.load(handle)["checkpoint"]["summary"], "Looked at tests.yml.")
        state.main(["complete", "--state-dir", self.dir, "--repo", REPO, "--theme", "tests-and-checks", "--issue", "7"])
        output = io.StringIO()
        with redirect_stdout(output):
            state.main(["show", "--state-dir", self.dir])
        shown = json.loads(output.getvalue())
        self.assertIsNone(shown["checkpoint"])
        self.assertEqual(shown["cells"]["the-max-mix/tests-and-checks"]["issue"], 7)


if __name__ == "__main__":
    unittest.main()
