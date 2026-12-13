import io
import json
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))

import collect_timings
import pick_target
import tokens

ENV = {"GH_TOKEN_NVORKINN": "personal", "GH_TOKEN_NVOR_LABS": "labs", "GH_TOKEN": "fallback"}


class EnvNameTest(unittest.TestCase):
    def test_upper_cases_and_replaces_punctuation(self):
        self.assertEqual(tokens.env_name("nvorkinn"), "GH_TOKEN_NVORKINN")
        self.assertEqual(tokens.env_name("nvor-labs"), "GH_TOKEN_NVOR_LABS")
        self.assertEqual(tokens.env_name("a.b_c"), "GH_TOKEN_A_B_C")


class OwnerOfTest(unittest.TestCase):
    def test_reads_the_owner_of_a_repository_path(self):
        self.assertEqual(tokens.owner_of("repos/nvor-labs/home-stack/actions/runs"), "nvor-labs")
        self.assertEqual(tokens.owner_of("/repos/nvorkinn/countdown"), "nvorkinn")

    def test_none_for_other_paths(self):
        self.assertIsNone(tokens.owner_of("rate_limit"))
        self.assertIsNone(tokens.owner_of("repos"))
        self.assertIsNone(tokens.owner_of("users/nvorkinn/repos"))


class TokensTest(unittest.TestCase):
    def test_each_owner_gets_its_own_token(self):
        chosen = tokens.Tokens.from_env(ENV)
        self.assertEqual(chosen.for_path("repos/nvorkinn/media-stack/commits"), "personal")
        self.assertEqual(chosen.for_path("repos/nvor-labs/home-stack/pulls"), "labs")
        self.assertEqual(chosen.for_owner("NVOR-LABS"), "labs")

    def test_unknown_owner_and_non_repository_paths_fall_back(self):
        chosen = tokens.Tokens.from_env(ENV)
        self.assertEqual(chosen.for_path("repos/someone/else"), "fallback")
        self.assertEqual(chosen.for_path("rate_limit"), "fallback")

    def test_github_token_is_the_last_fallback(self):
        chosen = tokens.Tokens.from_env({"GITHUB_TOKEN": "actions"})
        self.assertEqual(chosen.for_path("repos/nvorkinn/x"), "actions")

    def test_empty_token_counts_as_none(self):
        # A token step the workflow skipped (an owner with no repositories) leaves its variable empty.
        chosen = tokens.Tokens.from_env({"GH_TOKEN_NVOR_LABS": "", "GH_TOKEN": "fallback"})
        self.assertEqual(chosen.for_path("repos/nvor-labs/x"), "fallback")
        self.assertIsNone(tokens.Tokens.from_env({}).for_path("repos/nvor-labs/x"))

    def test_constructed_by_owner(self):
        chosen = tokens.Tokens({"nvor-labs": "labs"}, default="d")
        self.assertEqual(chosen.for_owner("nvor-labs"), "labs")
        self.assertEqual(chosen.for_owner("nvorkinn"), "d")

    def test_resolve_wraps_a_single_token(self):
        self.assertEqual(tokens.resolve("one").for_path("repos/anyone/x"), "one")
        self.assertIsNone(tokens.resolve(None).for_path("repos/anyone/x"))
        chosen = tokens.Tokens.from_env(ENV)
        self.assertIs(tokens.resolve(chosen), chosen)


def fake_urlopen(seen, body):
    def urlopen(request, timeout=None):
        seen.append((request.full_url, request.get_header("Authorization")))
        return _Response(body)

    return urlopen


class _Response(io.BytesIO):
    def __init__(self, body):
        super().__init__(json.dumps(body).encode())
        self.headers = {}


class ClientsUseTheOwnersTokenTest(unittest.TestCase):
    def check(self, get):
        seen = []
        with mock.patch("urllib.request.urlopen", fake_urlopen(seen, {})):
            get("repos/nvorkinn/media-stack")
            get("repos/nvor-labs/home-stack/actions/workflows")
            get("repos/someone/public")
        self.assertEqual(
            [auth for _, auth in seen],
            ["Bearer personal", "Bearer labs", "Bearer fallback"],
        )

    def test_collect_timings(self):
        with mock.patch.dict(os.environ, ENV, clear=True):
            api = collect_timings.GitHubAPI(tokens.Tokens.from_env())
        self.check(api.get)

    def test_pick_target_reads_the_environment(self):
        with mock.patch.dict(os.environ, ENV, clear=True):
            client = pick_target.GitHub()
        self.check(client.get)

    def test_no_token_sends_no_authorization(self):
        seen = []
        with mock.patch.dict(os.environ, {}, clear=True), mock.patch("urllib.request.urlopen", fake_urlopen(seen, {})):
            pick_target.GitHub().get("repos/nvor-labs/public")
            collect_timings.GitHubAPI(None).get("repos/nvor-labs/public")
        self.assertEqual([auth for _, auth in seen], [None, None])


if __name__ == "__main__":
    unittest.main()
