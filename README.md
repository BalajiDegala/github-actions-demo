# GitHub Actions demo

A tiny temperature-conversion web app for learning how CI works.
The workflow to study is [`.github/workflows/ci.yml`](.github/workflows/ci.yml).

```
push / pull request
   ├── lint ─────────────────────┐
   └── test (3.11, 3.12, 3.13) ──┴──> package (run app, upload zip)
```

## Run locally

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/python -m pytest
.venv/bin/ruff check .
.venv/bin/python app.py   # then open http://localhost:8000/convert?c=100
```

## Experiments

1. **Break a test:** on a branch, change `32` to `33` in `app.py` and open a pull request. `test` fails and `package` is skipped.
2. **Break the lint:** add an unused `import os` to `app.py`. `lint` fails while `test` still passes.
3. **Grow the matrix:** add `"3.14"` to `python-version` and watch another job appear.
4. **Run it by hand:** Actions tab → CI → Run workflow.
5. **Get the output:** open a successful run and download `temperature-app` under Artifacts.
