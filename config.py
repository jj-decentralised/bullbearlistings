import os
import time
from pathlib import Path

# API
CODEX_API_URL = "https://graph.codex.io/graphql"

# Network IDs
SOLANA = 1399811149
ETHEREUM = 1

NETWORK_NAMES = {
    SOLANA: "Solana",
    ETHEREUM: "Ethereum",
}

# Time constants
SIX_MONTHS_SECONDS = 180 * 24 * 60 * 60


def six_months_ago() -> int:
    """Unix timestamp for 6 months ago."""
    return int(time.time()) - SIX_MONTHS_SECONDS


def now_ts() -> int:
    """Current unix timestamp."""
    return int(time.time())


# Stats type: FILTERED removes MEV, showing organic trading only
STATS_TYPE = "FILTERED"

# Output
OUTPUT_DIR = Path(os.getenv("OUTPUT_DIR", "./output"))
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Query limits
MAX_FILTER_TOKENS = 200
MAX_BARS_COUNTBACK = 1500
