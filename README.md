# Recon.AI × LangChain — quickstart

[![PyPI adapter](https://img.shields.io/badge/pypi%20adapter-pending-lightgrey)](https://github.com/Trustbyrecon/reconai-langchain)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

See **trust-style signals**, **drift**, and **recovery** on a short example arc—using the same integration shape you would use against a **deployed Recon** backend.

This repo is a **thin onboarding layer**: runnable examples and shareable copy. **Depth of evaluation, policy, and fleet analytics** live in **Recon.AI** and your deployment—not in demo heuristics here.

The **`reconai-langchain` adapter is not on PyPI yet**; installs use the public GitHub package (same as CI). After the first PyPI release, `requirements.txt` will pin the published package and the grey badge above will switch to a version badge.

## What you get in under five minutes

- Baseline agent output with no guard
- The same path wrapped with **`ReconMonitor.wrap`** (alias for `TrustGuard`)
- A drift example using **local demo scoring** (teaching only—not a substitute for deployed trust rules)
- A recovery demo (retry / reprompt; optional narration for recordings)

> **Demo vs production:** Examples use `dry_run` and lightweight local signals so they run anywhere. Wired deployments use your org’s trust configuration—see the **[reconai-langchain](https://github.com/Trustbyrecon/reconai-langchain)** README for API fields, not for parity with demo numbers.
>
> This quickstart focuses on developer visibility and local evaluation signals. Production deployments may incorporate additional context, policies, and runtime signals.

## Install

```bash
git clone https://github.com/Trustbyrecon/reconai-langchain-quickstart.git
cd reconai-langchain-quickstart
python -m venv .venv
source .venv/bin/activate   # Windows Git Bash: source .venv/Scripts/activate
python -m pip install -U pip
pip install -r requirements.txt
cp .env.example .env # optional; demos 01–04 use DummyAgent + dry_run
```

`requirements.txt` installs **`reconai-langchain[langchain]`** from the **[public adapter repo](https://github.com/Trustbyrecon/reconai-langchain)** until the package is published to PyPI; then it will track the PyPI release (see [reconai-langchain](https://pypi.org/project/reconai-langchain/) once live).

**Run this next** (fastest “aha” — plausible output, visible trust drop):

```bash
python examples/03_drift_detection/app.py
```

**Windows:** use forward slashes with `source` under Git Bash; **cmd.exe:** `.venv\Scripts\activate.bat`; **PowerShell:** `.venv\Scripts\Activate.ps1`.

Each `examples/**/app.py` prepends the repo root to `sys.path`, so you can run:

```bash
python examples/01_basic_agent/app.py
# or: python -m examples.01_basic_agent.app
```

## Run the arc

```bash
python examples/01_basic_agent/app.py
python examples/02_agent_with_recon/app.py
python examples/03_drift_detection/app.py
python examples/04_recovery_loop/app.py
```

**Optional (requires `OPENAI_API_KEY`, not in CI):** after `pip install -r requirements-llm.txt`, run `python examples/05_real_langchain_agent/app.py`.

Or: `make examples` / `bash scripts/run_all_examples.sh` (examples `01`–`04` only).

## One-line integration

```python
from reconai import ReconConfig, ReconMonitor

guarded = ReconMonitor.wrap(agent, ReconConfig(dry_run=True, team_id="your_team"))
result = guarded.invoke({"input": "Your task"})
```

For a live Recon backend, set `dry_run=False` and configure credentials / `base_url` per the **[adapter README](https://github.com/Trustbyrecon/reconai-langchain)**.

## Docs in this repo

| Doc | Purpose |
|-----|---------|
| [docs/langchain-integration.md](docs/langchain-integration.md) | How this repo relates to the PyPI package |
| [docs/reflex-score.md](docs/reflex-score.md) | Talking about trust scores in demos (without over-claiming) |
| [docs/ghostlog.md](docs/ghostlog.md) | Local execution timeline for demos |
| [docs/demo-script.md](docs/demo-script.md) | Suggested live or recorded flow |

## Assets

Add GIFs or screenshots under [`assets/`](assets/README.md).

## License

MIT — see [LICENSE](LICENSE).

## Links

- **Adapter (source + future PyPI):** [Trustbyrecon/reconai-langchain](https://github.com/Trustbyrecon/reconai-langchain)
- **CI (quickstart-smoke):** [workflow runs](https://github.com/Trustbyrecon/reconai-langchain-quickstart/actions/workflows/ci.yml) — add the status badge back to this README after the workflow is green on `main`.
