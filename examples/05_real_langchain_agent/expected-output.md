# Example 05 — gated

- **Without** `OPENAI_API_KEY`: the script prints a skip message and exits `0`.
- **With** key: install extras first — `pip install -r requirements-llm.txt` from the quickstart folder — then run the script.
- **401 / invalid API key**: use a real secret from [OpenAI API keys](https://platform.openai.com/api-keys). Placeholders or truncated keys will fail; check `.env` for spaces or smart quotes.

This example is **not** part of `scripts/run_all_examples.sh` or CI smoke runs.
