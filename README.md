# Recon.AI × LangChain — quickstart

[![CI](https://github.com/Trustbyrecon/reconai-langchain-quickstart/actions/workflows/ci.yml/badge.svg)](https://github.com/Trustbyrecon/reconai-langchain-quickstart/actions/workflows/ci.yml)
[![PyPI dependency](https://img.shields.io/pypi/v/reconai-langchain.svg)](https://pypi.org/project/reconai-langchain/)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)](https://pypi.org/project/reconai-langchain/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

See **trust-style signals**, **drift**, and **recovery** on a short example arc—using the same integration shape you would use against a **deployed Recon** backend.

This repo is a **thin onboarding layer**: runnable examples and shareable copy. **Depth of evaluation, policy, and fleet analytics** live in **Recon.AI** and your deployment—not in demo heuristics here.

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
pip install -r requirements.txt
cp .env.example .env # optional; demos 01–04 use DummyAgent + dry_run
```

`requirements.txt` installs **`reconai-langchain[langchain]`** from **PyPI** (see [reconai-langchain](https://pypi.org/project/reconai-langchain/)).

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

- **Adapter (PyPI + API):** [Trustbyrecon/reconai-langchain](https://github.com/Trustbyrecon/reconai-langchain)
