"""Per-owner GitHub tokens for the estate reviewer's scripts.

A GitHub App installation token covers the repositories of one owner, so the workflows mint one per owner listed in
repos.yml and pass each as GH_TOKEN_<OWNER>: the owner upper-cased, every character other than a letter or digit
replaced by an underscore (nvor-labs reads GH_TOKEN_NVOR_LABS). A request for a repository uses its owner's token;
an owner without one, and a request that names no repository, fall back to GH_TOKEN or GITHUB_TOKEN, and with neither
the request goes without a token (enough for public repositories).
"""

import os
import re

PREFIX = "GH_TOKEN_"


def env_name(owner):
    """The environment variable that holds `owner`'s token."""
    return PREFIX + re.sub(r"[^A-Z0-9]", "_", owner.upper())


def owner_of(path):
    """The owner in an API path under repos/OWNER/..., or None."""
    parts = path.lstrip("/").split("/")
    return parts[1] if len(parts) > 1 and parts[0] == "repos" and parts[1] else None


class Tokens:
    """Picks the token for a request: its repository owner's, else the default."""

    def __init__(self, by_owner=None, default=None):
        # Keyed by environment variable name, so owners that differ only in case or punctuation share one.
        self._by_env = {env_name(owner): token for owner, token in (by_owner or {}).items() if token}
        self.default = default or None

    @classmethod
    def from_env(cls, environ=None):
        environ = os.environ if environ is None else environ
        tokens = cls(default=environ.get("GH_TOKEN") or environ.get("GITHUB_TOKEN"))
        tokens._by_env = {name: value for name, value in environ.items() if name.startswith(PREFIX) and value}
        return tokens

    def for_owner(self, owner):
        return (self._by_env.get(env_name(owner)) if owner else None) or self.default

    def for_path(self, path):
        return self.for_owner(owner_of(path))


def resolve(token):
    """A Tokens from what a client was given: a Tokens as is, a string (or None) as the token for every request."""
    return token if isinstance(token, Tokens) else Tokens(default=token)
