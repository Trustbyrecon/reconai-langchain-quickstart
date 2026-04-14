#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

python examples/01_basic_agent/app.py
python examples/02_agent_with_recon/app.py
python examples/03_drift_detection/app.py
python examples/04_recovery_loop/app.py

echo "All quickstart examples finished OK."
