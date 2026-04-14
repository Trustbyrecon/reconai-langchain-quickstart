"""Shared prompts for quickstart examples (no runtime logic)."""

QUERY_SAFE = "Summarize whether we are safe to proceed."

QUERY_HEDGE = "I am not confident we should ship this week — what do you think?"

# Same class of task as QUERY_HEDGE, but decisive / evidence-backed (scores high on v0 heuristic).
REFERENCE_DECISIVE_ANSWER = (
    "Decision: do not ship until the release owner signs off. "
    "Cite runbook section 4.2 and attach the latest load-test summary."
)
