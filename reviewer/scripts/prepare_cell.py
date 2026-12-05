#!/usr/bin/env python3
"""Prepares one review cell for the Claude Code Action: renders the prompt and installs the reader subagent.

    prepare_cell.py --config reviewer/config.yml --reviewer-dir reviewer --state-dir S --work-dir W --target-dir T \
        --repo OWNER/NAME --theme THEME --turns N [--open-issue-file F]

Writes W/prompt.md and T/.claude/agents/reader.md (the reader with the model from config added; T is a throwaway
checkout, so overwriting a file of the same name there is harmless). Prints the Claude CLI arguments and, when
GITHUB_OUTPUT is set, writes them there as `claude_args`.
"""

import argparse
import datetime
import os
import re
import shlex
import sys

import yaml

import state as state_module
from state import repo_name


def read(path, default=""):
    try:
        with open(path, encoding="utf-8") as handle:
            return handle.read().strip()
    except FileNotFoundError:
        return default


def read_prompt(path):
    """A prompt file without its HTML comments, which are notes for maintainers, not for the model."""
    return re.sub(r"<!--.*?-->\n*", "", read(path), flags=re.DOTALL).strip()


def render(template, values):
    # One pass over the placeholders, so text substituted in (an issue body, a checkpoint) is never re-expanded.
    out = []
    rest = template
    while True:
        start = rest.find("{{")
        end = rest.find("}}", start + 2) if start >= 0 else -1
        if start < 0 or end < 0:
            out.append(rest)
            return "".join(out)
        key = rest[start + 2 : end]
        out.append(rest[:start])
        out.append(values[key] if key in values else rest[start : end + 2])
        rest = rest[end + 2 :]


def reader_agent(source, model):
    """Adds `model` to the reader's frontmatter: every model choice lives in config.yml."""
    if not source.startswith("---\n"):
        raise ValueError("reader.md has no frontmatter")
    head, body = source[4:].split("\n---\n", 1)
    meta = yaml.safe_load(head) or {}
    meta["model"] = model
    return "---\n" + yaml.safe_dump(meta, sort_keys=False, width=120) + "---\n" + body


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for name in ("--config", "--reviewer-dir", "--state-dir", "--work-dir", "--target-dir", "--repo", "--theme"):
        parser.add_argument(name, required=True)
    parser.add_argument("--turns", type=int, required=True)
    parser.add_argument("--open-issue-file")
    args = parser.parse_args(argv)

    with open(args.config, encoding="utf-8") as handle:
        config = yaml.safe_load(handle)
    models = config["models"]

    checkpoint = state_module.load(args.state_dir).get("checkpoint") or {}
    resuming = checkpoint.get("repo") == args.repo and checkpoint.get("theme") == args.theme
    values = {
        "REPO": args.repo,
        "REPO_NAME": repo_name(args.repo),
        "THEME": args.theme,
        "THEME_PROMPT": read_prompt(os.path.join(args.reviewer_dir, "themes", f"{args.theme}.md")),
        "SKEPTIC_PROMPT": read_prompt(os.path.join(args.reviewer_dir, "prompts", "skeptic.md")),
        "DATE": datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%d"),
        "TARGET_DIR": args.target_dir,
        "STATE_DIR": args.state_dir,
        "REVIEWER_DIR": args.reviewer_dir,
        "WORK_DIR": args.work_dir,
        "CHECKPOINT": (checkpoint.get("summary") or "") if resuming else "",
        "OPEN_ISSUE": read(args.open_issue_file) if args.open_issue_file else "",
    }
    for key in ("THEME_PROMPT", "SKEPTIC_PROMPT"):
        if not values[key]:
            parser.error(f"{key} is empty: is there a prompt file for {args.theme}?")
    for key in ("CHECKPOINT", "OPEN_ISSUE"):
        values[key] = values[key] or "(none)"

    os.makedirs(args.work_dir, exist_ok=True)
    template = read_prompt(os.path.join(args.reviewer_dir, "prompts", "review.md"))
    with open(os.path.join(args.work_dir, "prompt.md"), "w", encoding="utf-8") as handle:
        handle.write(render(template, values) + "\n")

    agents_dir = os.path.join(args.target_dir, ".claude", "agents")
    os.makedirs(agents_dir, exist_ok=True)
    with open(os.path.join(agents_dir, "reader.md"), "w", encoding="utf-8") as handle:
        handle.write(
            reader_agent(read_prompt(os.path.join(args.reviewer_dir, "agents", "reader.md")) + "\n", models["reader"])
        )

    # Pre-approved tools. The Action's auto permission mode can approve more (e.g. read-only gh calls); the GitHub token
    # it gets is read-only, so nothing can be written to GitHub either way.
    claude_args = [
        "--model",
        models["main"],
        "--effort",
        models["main_effort"],
        "--max-turns",
        str(args.turns),
        "--add-dir",
        args.state_dir,
        "--add-dir",
        args.work_dir,
        "--add-dir",
        args.reviewer_dir,
        "--allowedTools",
        "Read,Grep,Glob,Write,Edit,Task,Bash(jq *),Bash(gh api *),Bash(gh run *),Bash(gh pr *)",
        "--disallowedTools",
        "WebFetch,WebSearch",
    ]
    line = shlex.join(claude_args)
    print(line)
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as handle:
            handle.write(f"claude_args={line}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
