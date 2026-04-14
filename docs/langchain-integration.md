# LangChain integration

**Where code lives**

The Python adapter—callbacks, guard/wrap surface, tests, and PyPI packaging—is **[reconai-langchain](https://github.com/Trustbyrecon/reconai-langchain)** ([PyPI](https://pypi.org/project/reconai-langchain/)).

This **quickstart** repo is intentionally thin: it depends on that package via **`requirements.txt`** (PyPI) and adds runnable examples plus docs you can share.

This quickstart focuses on developer visibility and local evaluation signals.  
Production deployments may incorporate additional context, policies, and runtime signals.

**Demo vs production**

Examples default to **`dry_run`** and **local demo scoring** so they run in CI and on laptops without a backend. **Depth of evaluation, policy rules, and fleet observability** come from **your Recon deployment and entitlements**, not from the quickstart tree. Treat demo numbers as **illustrative**.

**Surfaces developers touch (adapter)**

- `TrustGuard` / `ReconMonitor.wrap` — wrap callables with `run()` / `invoke()` / `__call__`
- `ReconCallbackHandler` — LangChain callbacks (optional); can feed a **GhostLog** for tool/chain steps
- `ReconConfig` — e.g. `dry_run`, team scoping, narration/recovery toggles for demos, `enable_ghostlog`
- `GhostLog`, `print_ghostlog_timeline` — in-process timeline for demos and debugging (see [ghostlog.md](ghostlog.md))

For **credential fields, base URLs, and wiring to a live backend**, use the **package README** as the source of truth—not this folder’s narrative alone.
