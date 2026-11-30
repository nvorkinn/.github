#!/usr/bin/env python3
"""Reads and writes state.json on the reviewer's state branch (checked out at --state-dir).

    {"cells": {"<repo-name>/<theme>": {"last_reviewed": "2026-12-01T03:40:00Z", "issue": 123}},
     "checkpoint": {"repo": "nvorkinn/x", "theme": "...", "since": "...Z", "summary": "..."} | null}

A missing state.json is empty state. Commands:

    state.py complete   --state-dir D --repo OWNER/NAME --theme T [--issue N]
    state.py checkpoint --state-dir D --repo OWNER/NAME --theme T --summary-file F
    state.py clear-checkpoint --state-dir D
    state.py show       --state-dir D
"""

import argparse
import datetime
import json
import os
import sys
import tempfile

STATE_FILE = "state.json"


def now_utc():
    return datetime.datetime.now(datetime.timezone.utc)


def format_time(moment):
    return moment.astimezone(datetime.timezone.utc).replace(microsecond=0).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_time(text):
    if not text:
        return None
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00")).astimezone(datetime.timezone.utc)


def repo_name(repo):
    """nvorkinn/the-max-mix -> the-max-mix: the name used for notes/, timings/ and cell keys."""
    return repo.split("/")[-1]


def cell_key(repo, theme):
    return f"{repo_name(repo)}/{theme}"


def empty_state():
    return {"cells": {}, "checkpoint": None}


def load(state_dir):
    path = os.path.join(state_dir, STATE_FILE)
    try:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    except FileNotFoundError:
        return empty_state()
    state = empty_state()
    state["cells"] = data.get("cells") or {}
    state["checkpoint"] = data.get("checkpoint") or None
    return state


def save(state_dir, state):
    os.makedirs(state_dir, exist_ok=True)
    handle = tempfile.NamedTemporaryFile("w", dir=state_dir, prefix=".state.", suffix=".json", delete=False,
                                         encoding="utf-8")
    with handle:
        json.dump(state, handle, indent=2, sort_keys=True)
        handle.write("\n")
    os.replace(handle.name, os.path.join(state_dir, STATE_FILE))


def complete(state, repo, theme, issue=None, when=None):
    """Records a finished review of the cell and clears its checkpoint. Without an issue, the last one is kept."""
    cell = state["cells"].setdefault(cell_key(repo, theme), {})
    cell["last_reviewed"] = format_time(when or now_utc())
    if issue is not None:
        cell["issue"] = issue
    checkpoint = state.get("checkpoint")
    if checkpoint and checkpoint.get("repo") == repo and checkpoint.get("theme") == theme:
        state["checkpoint"] = None
    return state


def checkpoint(state, repo, theme, summary, when=None):
    """Records a review left unfinished, so the next night resumes it. A repeated checkpoint keeps its `since`."""
    previous = state.get("checkpoint")
    since = format_time(when or now_utc())
    if previous and previous.get("repo") == repo and previous.get("theme") == theme and previous.get("since"):
        since = previous["since"]
    state["checkpoint"] = {"repo": repo, "theme": theme, "since": since, "summary": summary}
    return state


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)

    def command(name, help_text, cell=True):
        sub = commands.add_parser(name, help=help_text)
        sub.add_argument("--state-dir", required=True)
        if cell:
            sub.add_argument("--repo", required=True, help="owner/name")
            sub.add_argument("--theme", required=True)
        return sub

    command("complete", "record a finished review").add_argument("--issue", type=int)
    command("checkpoint", "record an unfinished review").add_argument("--summary-file", required=True)
    command("clear-checkpoint", "drop the open checkpoint", cell=False)
    command("show", "print state.json", cell=False)
    args = parser.parse_args(argv)

    state = load(args.state_dir)
    if args.command == "show":
        json.dump(state, sys.stdout, indent=2, sort_keys=True)
        sys.stdout.write("\n")
        return 0
    if args.command == "complete":
        complete(state, args.repo, args.theme, args.issue)
    elif args.command == "checkpoint":
        with open(args.summary_file, encoding="utf-8") as handle:
            checkpoint(state, args.repo, args.theme, handle.read().strip())
    elif args.command == "clear-checkpoint":
        state["checkpoint"] = None
    save(args.state_dir, state)
    return 0


if __name__ == "__main__":
    sys.exit(main())
