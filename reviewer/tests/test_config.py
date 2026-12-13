import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))

import pick_target
import tokens

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
CONFIG = os.path.join(ROOT, "reviewer", "config.yml")
REPOS = os.path.join(ROOT, "reviewer", "repos.yml")
REVIEW_WORKFLOW = os.path.join(ROOT, ".github", "workflows", "review.yml")
CELL_WORKFLOW = os.path.join(ROOT, ".github", "workflows", "review-cell.yml")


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


class OwnerTokensTest(unittest.TestCase):
    """Each owner in repos.yml gets an app token in both workflows, passed to the script that reads its repositories."""

    def check(self, workflow_path, job, step_name):
        steps = pick_target.load_yaml(workflow_path)["jobs"][job]["steps"]
        token_steps = {
            step["with"]["owner"]: step["id"]
            for step in steps
            if step.get("uses", "").startswith("actions/create-github-app-token@") and step["id"].startswith("app-")
        }
        env = next(step for step in steps if step.get("name") == step_name)["env"]
        for owner in sorted({entry["repo"].split("/", 1)[0] for entry in pick_target.load_repos(REPOS)}):
            with self.subTest(owner=owner):
                self.assertIn(owner, token_steps, f"no app token step for {owner}")
                step_id = token_steps[owner]
                self.assertIn(f"steps.repos.outputs.{owner.replace('-', '_')} != ''", steps_by_id(steps)[step_id]["if"])
                self.assertEqual(env.get(tokens.env_name(owner)), f"${{{{ steps.{step_id}.outputs.token }}}}")

    def test_collect_timings(self):
        self.check(REVIEW_WORKFLOW, "setup", "Collect timings")

    def test_pick_target(self):
        self.check(CELL_WORKFLOW, "review", "Pick the cell")


def steps_by_id(steps):
    return {step["id"]: step for step in steps if "id" in step}


if __name__ == "__main__":
    unittest.main()
