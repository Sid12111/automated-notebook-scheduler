#!/usr/bin/env bash
# Usage:
# ./init_repo.sh <remote-url> [branch]
# Example:
# ./init_repo.sh git@github.com:youruser/yourrepo.git main

set -euo pipefail
REMOTE_URL="${1:-}"
BRANCH="${2:-main}"

if [ -z "$REMOTE_URL" ]; then
  echo "Usage: $0 <remote-url> [branch]"
  exit 2
fi

git init
git add .
git commit -m "Initial commit: Automated notebook scheduler scaffold"
git branch -M "$BRANCH"
git remote add origin "$REMOTE_URL"
git push -u origin "$BRANCH"
