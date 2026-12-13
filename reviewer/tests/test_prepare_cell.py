import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))

import prepare_cell

REVIEWER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


class RenderTest(unittest.TestCase):
    def test_substituted_text_is_not_expanded_again(self):
        out = prepare_cell.render("a {{X}} b {{Y}} {{UNKNOWN}}", {"X": "{{Y}}", "Y": "y"})
        self.assertEqual(out, "a {{Y}} b y {{UNKNOWN}}")

    def test_reader_gets_the_model_from_config(self):
        source = "---\nname: reader\ntools: Read, Grep\n---\n\nBody.\n"
        out = prepare_cell.reader_agent(source, "haiku")
        self.assertTrue(out.startswith("---\nname: reader\ntools: Read, Grep\nmodel: haiku\n---\n"))
        self.assertTrue(out.endswith("\nBody.\n"))


class MainTest(unittest.TestCase):
    def test_renders_every_placeholder_in_the_real_prompts(self):
        with tempfile.TemporaryDirectory() as tmp:
            state, work, target = (os.path.join(tmp, name) for name in ("state", "work", "target"))
            os.makedirs(state)
            with open(os.path.join(state, "state.json"), "w") as handle:
                json.dump(
                    {
                        "cells": {},
                        "checkpoint": {
                            "repo": "nvorkinn/x",
                            "theme": "tests-and-checks",
                            "since": "2026-12-01T03:20:00Z",
                            "summary": "Halfway.",
                        },
                    },
                    handle,
                )
            issue = os.path.join(tmp, "issue.md")
            with open(issue, "w") as handle:
                handle.write("Old report {{REPO}}")
            argv = [
                "--config",
                os.path.join(REVIEWER, "config.yml"),
                "--reviewer-dir",
                REVIEWER,
                "--state-dir",
                state,
                "--work-dir",
                work,
                "--target-dir",
                target,
                "--repo",
                "nvor-labs/x",  # moved owner since the checkpoint: it still resumes
                "--theme",
                "tests-and-checks",
                "--turns",
                "37",
                "--open-issue-file",
                issue,
            ]
            self.assertEqual(prepare_cell.main(argv), 0)

            with open(os.path.join(work, "prompt.md")) as handle:
                prompt = handle.read()
            self.assertNotIn("<!--", prompt)
            self.assertNotIn("{{", prompt.replace("Old report {{REPO}}", ""))
            self.assertIn("Halfway.", prompt)
            self.assertIn("Old report {{REPO}}", prompt)
            self.assertIn(f"{state}/timings/x.json", prompt)

            with open(os.path.join(target, ".claude", "agents", "reader.md")) as handle:
                reader = handle.read()
            self.assertIn("\nmodel: haiku\n", reader)
            self.assertNotIn("<!--", reader)


if __name__ == "__main__":
    unittest.main()
