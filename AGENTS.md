# AGENTS.md

## Cursor Cloud specific instructions

### What this repo is

Single-product **Python CLI** — **Bull Bear Listings** (meme coin market analysis via [Codex.io](https://graph.codex.io/graphql)). There is no web server, Docker Compose, database, or test suite in this checkout.

### System prerequisites (one-time on fresh Ubuntu VMs)

If `python3 -m venv .venv` fails with `ensurepip is not available`, install the venv package once (not part of the VM update script):

```bash
sudo apt-get update && sudo apt-get install -y python3.12-venv
```

### Python environment

From repo root:

```bash
python3 -m venv .venv
source .venv/bin/activate   # or use .venv/bin/python directly
pip install -r requirements.txt
```

The VM update script recreates `.venv` if missing and reinstalls pip dependencies.

### Required configuration

Copy `.env.example` to `.env` and set a valid **`CODEX_API_KEY`** (from the [Codex dashboard](https://www.codex.io/)). The client sends it as the `Authorization` header on every GraphQL request. Without it, commands exit immediately with a clear error.

Optional: `OUTPUT_DIR` (default `./output`) for CSV/PNG artifacts.

### Running the application

Entry point: `main.py`. Use `.venv/bin/python main.py <command>` from `/workspace`.

| Command | Notes |
|---------|--------|
| `scan` | Standalone; writes `output/trending_meme_coins.csv` |
| `compare`, `smart-money` | Standalone |
| `lifecycle`, `whales`, `anomalies` | Require prior `scan` output CSV |
| `full` | Runs all analyses (needs API key; `scan` runs first) |

Common flags: `--network solana|ethereum|both`, `--limit N`, `--no-charts`.

Example smoke test after configuring the API key:

```bash
.venv/bin/python main.py scan --limit 5 --no-charts
```

### Lint / tests

No project linter or pytest suite is configured. Quick sanity checks:

```bash
.venv/bin/python -m compileall -q .
.venv/bin/python main.py --help
```

### Services

Only **outbound HTTPS to Codex.io** is required. No local services to start or stop.
