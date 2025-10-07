#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$HOME/repo"
cd "$REPO_DIR"

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python3 scripts/run_notebook.py --notebook "${NOTEBOOK_PATH:-notebooks/example.ipynb}"

if [ -n "${S3_BUCKET:-}" ]; then
  aws s3 sync outputs/ s3://${S3_BUCKET}/outputs/ --delete
fi
