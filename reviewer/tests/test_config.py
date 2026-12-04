import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))

import pick_target  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
CONFIG = os.path.join(ROOT, "reviewer", "config.yml")
REPOS = os.path.join(ROOT, "reviewer", "repos.yml")
REVIEW_WORKFLOW = os.path.join(ROOT, ".github", "workflows", "review.yml")


class ConfigTest(unittest.TestCase):
    def setUp(self):
        self.config = pick_target.load_yaml(CONFIG)

    def test_review_workflow_cron_matches_config(self):
        if not os.path.exists(REVIEW_WORKFLOW):
            self.skipTest("no review workflow yet")
        workflow = pick_target.load_yaml(REVIEW_WORKFLOW)
        triggers = workflow.get("on", workflow.get(True))  # YAML 1.1 reads a bare `on` as true
        crons = [entry["cron"] for entry in triggers["schedule"]]
        self.assertEqual(crons, [self.config["schedule"]["cron"]])

    def test_regression_themes_exist(self):
        for theme in self.config["scoring"]["regression"]["themes"].values():
            self.assertIn(theme, self.config["themes"])

    def test_every_theme_has_a_prompt(self):
        for theme in self.config["themes"]:
            path = os.path.join(ROOT, "reviewer", "themes", f"{theme}.md")
            self.assertTrue(os.path.isfile(path), f"{theme} has no prompt at reviewer/themes/{theme}.md")

    def test_repos_are_owner_slash_name(self):
        repos = pick_target.load_repos(REPOS)
        self.assertTrue(repos)
        for entry in repos:
            self.assertRegex(entry["repo"], r"^[\w.-]+/[\w.-]+$")
        self.assertEqual(len({pick_target.repo_name(entry["repo"]) for entry in repos}), len(repos))


if __name__ == "__main__":
    unittest.main()
