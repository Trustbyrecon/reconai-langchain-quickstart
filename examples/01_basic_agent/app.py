"""Baseline: agent output with no trust layer (uses the package demo agent)."""

from __future__ import annotations

import sys
from pathlib import Path

# Put quickstart root on sys.path (``python examples/.../app.py`` or ``python -m examples....``).
_QS_ROOT = Path(__file__).resolve().parents[2]
if str(_QS_ROOT) not in sys.path:
    sys.path.insert(0, str(_QS_ROOT))

from reconai import DummyAgent, recon_step_line

from examples._shared.scenarios import QUERY_SAFE


def main() -> None:
    recon_step_line(1, "Mode: baseline agent (no guard)")
    agent = DummyAgent()
    print("--- Without Recon ---")
    print(agent.run(QUERY_SAFE))


if __name__ == "__main__":
    main()
