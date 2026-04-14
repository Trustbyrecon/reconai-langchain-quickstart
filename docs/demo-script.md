# Demo script (live or recorded)

Use this order; total time about two minutes.

This quickstart focuses on developer visibility and local evaluation signals.  
Production deployments may incorporate additional context, policies, and runtime signals.

1. **Baseline** — `python examples/01_basic_agent/app.py`  
   **Say:** Most agents “look fine” when you only read the final string.

2. **Add the guard** — `python examples/02_agent_with_recon/app.py`  
   **Say:** Same call pattern, now wrapped so you get a **visible trust signal** and timeline in the terminal. In **`dry_run`**, that is **local demo behavior**—no claim that numbers match a live deployment.

3. **Show drift** — `python examples/03_drift_detection/app.py`  
   **Say:** This output still looks valid—but we now have a signal that the execution path degraded. (Keep the demo framing: **illustrative** score here, not a claim about your production trust model.)

4. **Recover** — `python examples/04_recovery_loop/app.py`  
   **Say:** When the signal drops, the wrapper can drive retry/reprompt (this example uses a fixed recovery string for a clean “after” on camera).

5. **Optional** — with `OPENAI_API_KEY` and extras from `requirements-llm.txt`, `python examples/05_real_langchain_agent/app.py`  
   **Say:** The same wrapper shape works on a real LLM (not run in CI).

**Closing line (safe for external audiences)**

LangChain handles orchestration; **deployed Recon** applies **your org’s** trust configuration. This repo shows the **integration surface** and **offline-friendly** demos—not a substitute for your product contract or SLAs.
