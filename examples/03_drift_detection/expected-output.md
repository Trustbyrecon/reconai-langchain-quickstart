# Expected output (illustrative)

You should see:

1. A hedged line from `DummyAgent` that *reads* plausible.
2. A **`[RECON] Reflex Score:`** line comparing a decisive reference answer (high trust) to the model output (lower trust), with **`(DEGRADED)`** when the gap is wide enough.
3. **`[RECON] Reason: weak evidence chain`** (v0 heuristic; server Reflex replaces this later).
4. A warning line: plausible output is not the same as safe trust.

Exact numeric values depend on the heuristic; the *shape* of the message is what you want in recordings.
