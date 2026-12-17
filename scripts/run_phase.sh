#!/usr/bin/env bash
set -e
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
if [[ -d .venv ]]; then source .venv/bin/activate; fi
if [[ -f .env.sh ]]; then source .env.sh; fi
mkdir -p reports
case "${1:-2}" in
  2) pytest -m phase2 ;;
  3) pytest -m phase3 ;;
  4) pytest -m phase4 ;;
  5) pytest -m phase5 ;;
  all) pytest ;;
  *) echo "Usage: $0 2|3|4|5|all"; exit 2 ;;
esac
printf '\nHTML report: %s/reports/lsv_report.html\n' "$ROOT"
