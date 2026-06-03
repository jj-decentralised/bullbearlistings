# AGENTS.md

## Cursor Cloud specific instructions

### What this repo is

Single Python CLI (**Bull Bear Listings**) for meme-coin market research via the [Codex.io](https://codex.io) GraphQL API. No local web server, database, or Docker services.

### Running commands

- Prefer the project virtualenv when present: `.venv/bin/python main.py <command>`
- Otherwise: `python3 main.py <command>` (requires `pip install -r requirements.txt`)
- CLI help: `python main.py --help`

### Required configuration

- Copy `.env.example` to `.env` and set `CODEX_API_KEY` (Codex API key used as the `Authorization` header).
- Optional: `OUTPUT_DIR` (default `./output`) for CSV/JSON/PNG artifacts.

### Commands (typical dev flow)

1. `scan` — discovers tokens and writes `output/trending_meme_coins.csv`
2. `lifecycle`, `whales`, `anomalies` — require prior `scan` output unless using `full`
3. `full` — runs all six analysis steps end-to-end

Use `--limit N`, `--network solana|ethereum|both`, and `--no-charts` to shorten runs during development.

### Lint / tests

No project linter or test suite is configured. Reasonable smoke checks:

- `python -m compileall -q .`
- `python main.py --help`

### Non-obvious environment notes

- On fresh Ubuntu images, `python3 -m venv` may fail until `python3.12-venv` is installed (`apt install python3.12-venv`). One-time system setup only; the VM update script does not install apt packages.
- The Codex API is external (`https://graph.codex.io/graphql`); outbound HTTPS is required. Without a valid `CODEX_API_KEY`, commands exit before any analysis runs.
- Matplotlib uses the Agg backend for headless chart generation; no display server is needed.
