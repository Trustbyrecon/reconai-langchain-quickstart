"""Optional: real LLM + LangChain (not run in CI — requires OPENAI_API_KEY)."""

from __future__ import annotations

import os
import sys
from pathlib import Path

_QS_ROOT = Path(__file__).resolve().parents[2]
if str(_QS_ROOT) not in sys.path:
    sys.path.insert(0, str(_QS_ROOT))


def _load_dotenv_from_cwd() -> None:
    """Load ``.env`` from the current working directory (no python-dotenv dependency).

    Does not override variables already set in the environment (so ``export`` still wins).
    """

    env_path = Path.cwd() / ".env"
    if not env_path.is_file():
        return
    for raw in env_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        if not key or key in os.environ:
            continue
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        os.environ[key] = value


def main() -> None:
    _load_dotenv_from_cwd()
    if not os.environ.get("OPENAI_API_KEY", "").strip():
        print(
            "Skip: set OPENAI_API_KEY for examples/05_real_langchain_agent/app.py "
            "(omitted from CI smoke runs).\n"
            "  • Put OPENAI_API_KEY=... in .env (see .env.example), or\n"
            "  • export OPENAI_API_KEY=... in your shell "
            "(assignment alone is not visible to child processes).",
        )
        sys.exit(0)

    try:
        from langchain_core.prompts import ChatPromptTemplate
        from langchain_openai import ChatOpenAI
    except ImportError:
        print(
            "Missing optional dependencies for example 05. From reconai-langchain-quickstart run:\n"
            "  pip install -r requirements-llm.txt\n"
            "or: pip install langchain-openai langchain-core",
        )
        sys.exit(1)

    from reconai import ReconConfig, ReconMonitor, recon_step_line

    recon_step_line(1, "Mode: live ChatOpenAI behind ReconMonitor.wrap")

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "Answer in one short paragraph. If unsure, say so plainly."),
            ("human", "{input}"),
        ],
    )
    chain = prompt | llm

    class LCAdapter:
        def invoke(self, payload: object, **_: object) -> str:
            if not isinstance(payload, dict):
                raise TypeError("expected dict with input key")
            msg = chain.invoke({"input": payload["input"]})
            return getattr(msg, "content", str(msg))

    agent = LCAdapter()
    guarded = ReconMonitor.wrap(agent, ReconConfig(dry_run=True, team_id="quickstart"))
    try:
        out = guarded.invoke({"input": "List two risks of shipping without load testing."})
    except Exception as exc:
        err = str(exc).lower()
        if type(exc).__name__ == "AuthenticationError" or "401" in err or "invalid_api_key" in err:
            print(
                "OpenAI rejected the API key (401). Fix the key, then retry.\n"
                "  • Create or copy a secret key from https://platform.openai.com/api-keys\n"
                "  • In .env use the full OPENAI_API_KEY (not a placeholder; no stray spaces)\n"
                "  • Or export OPENAI_API_KEY in this shell with the full secret key",
                file=sys.stderr,
            )
            sys.exit(1)
        raise
    print(out)


if __name__ == "__main__":
    main()
