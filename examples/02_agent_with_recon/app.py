"""Same baseline agent wrapped with ReconMonitor — production reliability hook."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

_QS_ROOT = Path(__file__).resolve().parents[2]
if str(_QS_ROOT) not in sys.path:
    sys.path.insert(0, str(_QS_ROOT))

from reconai import DummyAgent, ReconConfig, ReconMonitor, print_ghostlog_timeline, recon_step_line

from examples._shared.scenarios import QUERY_SAFE


def main() -> None:
    recon_step_line(1, "Mode: ReconMonitor.wrap + GhostLog enabled")
    logging.basicConfig(level=logging.INFO)
    logging.getLogger("reconai").setLevel(logging.DEBUG)

    agent = DummyAgent()
    config = ReconConfig(
        dry_run=True,
        team_id="quickstart",
        source="langchain-quickstart",
        enable_ghostlog=True,
    )
    guarded = ReconMonitor.wrap(agent, config)

    print("--- With Recon (dry_run logging to stderr) ---")
    result = guarded.invoke(QUERY_SAFE)
    print(result)
    print("--- GhostLog (terminal overlay) ---")
    if guarded.ghostlog:
        print_ghostlog_timeline(guarded.ghostlog)


if __name__ == "__main__":
    main()
