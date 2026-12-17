#!/usr/bin/env bash
set -e
cd "$(dirname "$0")/.."
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements_host.txt
mkdir -p reports
printf '\nHost setup complete. Activate with: source .venv/bin/activate\n'
