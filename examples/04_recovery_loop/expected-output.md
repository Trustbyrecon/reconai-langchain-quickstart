# Expected output (illustrative)

With `demo_narration=True`, TrustGuard prints a short line such as “Recon detected low confidence” before recovery.

The recovery engine retries the agent, then reprompts if needed (see `packages/reconai-langchain/reconai/recovery.py`).

Final stdout includes the recovered string (content depends on `DummyAgent` behavior on retry/reprompt).
