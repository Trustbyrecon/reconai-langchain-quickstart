"""Plausible output vs trust: show Reflex-style degradation without recovery."""

from __future__ import annotations

import sys
from pathlib import Path

_QS_ROOT = Path(__file__).resolve().parents[2]
if str(_QS_ROOT) not in sys.path:
    sys.path.insert(0, str(_QS_ROOT))

from reconai import DummyAgent, TrustScorer, describe_reflex_reason

from examples._shared.scenarios import QUERY_HEDGE, REFERENCE_DECISIVE_ANSWER


def main() -> None:
    agent = DummyAgent()
    query = QUERY_HEDGE
    raw_output = agent.run(query)

    print("--- Model output (can look reasonable) ---")
    print(raw_output)

    scorer = TrustScorer({})
    score_ref = scorer.evaluate(query, REFERENCE_DECISIVE_ANSWER)
    score_act = scorer.evaluate(query, raw_output)

    degraded = score_act.value < score_ref.value - 0.05
    status = "DEGRADED" if degraded else "STABLE"
    print(
        f"[RECON] Reflex Score: {score_ref.value:.2f} -> {score_act.value:.2f} ({status})",
    )
    print(f"[RECON] Reason: {describe_reflex_reason(score_act)}")
    print("WARNING: Output still looks valid -- but trust has dropped")


if __name__ == "__main__":
    main()
