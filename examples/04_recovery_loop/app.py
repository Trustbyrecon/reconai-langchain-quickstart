"""Low confidence triggers recovery (retry / reprompt) — self-healing path."""

from __future__ import annotations

import sys
from pathlib import Path

_QS_ROOT = Path(__file__).resolve().parents[2]
if str(_QS_ROOT) not in sys.path:
    sys.path.insert(0, str(_QS_ROOT))

from reconai import DummyAgent, ReconConfig, ReconMonitor, recon_step_line

from examples._shared.scenarios import QUERY_HEDGE


def main() -> None:
    recon_step_line(1, "Mode: autonomous recovery (demo-fixed output optional)")
    agent = DummyAgent()
    # `demo_fixed_recovery_response` guarantees a crisp “after” for recordings; remove it to
    # exercise live retry/reprompt against your own LangChain agent.
    config = ReconConfig(
        dry_run=True,
        team_id="quickstart",
        source="langchain-quickstart",
        demo_narration=True,
        demo_narration_pause_sec=0.35,
        demo_fixed_recovery_response=(
            "RECOVERED: Stabilized output after trust-guided retry (demo)."
        ),
    )
    guarded = ReconMonitor.wrap(agent, config)

    print("--- Autonomous recovery (narration on stdout) ---")
    result = guarded.run(QUERY_HEDGE)
    print("--- Final returned output ---")
    print(result)


if __name__ == "__main__":
    main()
