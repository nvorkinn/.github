#!/usr/bin/env bash
# Checks out and commits the reviewer's state branch (state.repo and state.branch in reviewer/config.yml).
#
#   state_branch.sh checkout DIR        clone the branch into DIR; when it doesn't exist yet, start it from reviewer/seed/
#   state_branch.sh commit DIR MESSAGE  commit everything in DIR and push, rebasing onto newer state if needed
#
# Run from the .github checkout's root, with GH_TOKEN allowed to push to the state repository.
set -euo pipefail

: "${GH_TOKEN:?GH_TOKEN must hold a token that can push to the state repository}"
config() { python -c 'import sys, yaml; print(yaml.safe_load(open("reviewer/config.yml"))["state"][sys.argv[1]])' "$1"; }
REPO=$(config repo)
BRANCH=$(config branch)
URL="https://x-access-token:${GH_TOKEN}@github.com/${REPO}.git"

case "$1" in
  checkout)
    dir=$2
    # Exit code 2 means the branch doesn't exist; anything else non-zero is a real failure, not an empty state.
    status=0
    git ls-remote --exit-code --heads "$URL" "$BRANCH" > /dev/null || status=$?
    if [ "$status" -eq 0 ]; then
      git clone --quiet --depth 1 --branch "$BRANCH" "$URL" "$dir"
    elif [ "$status" -ne 2 ]; then
      echo "::error::Couldn't reach $REPO (git ls-remote exit $status)."
      exit 1
    else
      echo "No $BRANCH branch on $REPO yet: starting it from reviewer/seed/."
      git init --quiet --initial-branch "$BRANCH" "$dir"
      git -C "$dir" remote add origin "$URL"
      cp -R reviewer/seed/. "$dir/"
    fi
    git -C "$dir" config user.name "github-actions[bot]"
    git -C "$dir" config user.email "41898282+github-actions[bot]@users.noreply.github.com"
    ;;
  commit)
    dir=$2
    message=$3
    git -C "$dir" add -A
    if git -C "$dir" diff --cached --quiet; then
      echo "No state changes."
      exit 0
    fi
    git -C "$dir" commit --quiet -m "$message"
    for attempt in 1 2 3 4; do
      if git -C "$dir" push --quiet origin "HEAD:$BRANCH"; then
        exit 0
      fi
      echo "Push rejected (attempt $attempt); rebasing onto the remote state."
      sleep $((attempt * 5))
      git -C "$dir" pull --quiet --rebase origin "$BRANCH" || true
    done
    echo "::error::Couldn't push the state to $REPO $BRANCH."
    exit 1
    ;;
  *)
    echo "usage: $0 checkout DIR | commit DIR MESSAGE" >&2
    exit 2
    ;;
esac
