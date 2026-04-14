# Publishing this folder as its own GitHub repository

The **canonical** public quickstart is **[Trustbyrecon/reconai-langchain-quickstart](https://github.com/Trustbyrecon/reconai-langchain-quickstart)** with `reconai-langchain` installed from **PyPI** via `requirements.txt`.

If you are **forking** or copying this tree into a new repo (without the monorepo path dependency):

1. Replace the editable install in `requirements.txt` with a published version, for example:

   ```text
   reconai-langchain[langchain]>=0.1.0
   ```

2. Use the workflow in `.github/workflows/ci.yml` in this folder (it assumes the quickstart is repo root).

3. Keep **integration code out of this repo** — fix bugs and ship features in `reconai-langchain` (PyPI), then bump the version pin here.

This avoids long-term drift between “demo” and “library”.
