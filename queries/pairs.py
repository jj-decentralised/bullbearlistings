"""Detailed pair statistics queries using getDetailedPairStats."""

from codex_client import CodexClient
from config import STATS_TYPE


STATS_FIELDS = """
    statsUsd {
        volume { currentValue previousValue change }
        buyVolume { currentValue previousValue change }
        sellVolume { currentValue previousValue change }
        open { currentValue }
        highest { currentValue }
        lowest { currentValue }
        close { currentValue }
        liquidity { currentValue previousValue change }
    }
    statsNonCurrency {
        transactions { currentValue previousValue change }
        buys { currentValue previousValue change }
        sells { currentValue previousValue change }
        traders { currentValue previousValue change }
        buyers { currentValue previousValue change }
        sellers { currentValue previousValue change }
    }
"""

GET_DETAILED_PAIR_STATS_QUERY = f"""
query GetDetailedPairStats(
    $pairAddress: String!,
    $networkId: Int!,
    $tokenOfInterest: TokenOfInterest,
    $statsType: TokenPairStatisticsType
) {{
    getDetailedPairStats(
        pairAddress: $pairAddress
        networkId: $networkId
        tokenOfInterest: $tokenOfInterest
        statsType: $statsType
    ) {{
        pairAddress
        networkId
        stats_day1 {{
            {STATS_FIELDS}
        }}
        stats_week1 {{
            {STATS_FIELDS}
        }}
        stats_day30 {{
            {STATS_FIELDS}
        }}
    }}
}}
"""


def _extract_timeframe(stats: dict | None) -> dict:
    """Extract a flat dict from one timeframe's stats."""
    if not stats:
        return {}

    result = {}
    usd = stats.get("statsUsd", {})
    non_currency = stats.get("statsNonCurrency", {})

    for key in ["volume", "buyVolume", "sellVolume", "liquidity"]:
        field = usd.get(key, {})
        result[f"{key}_current"] = field.get("currentValue")
        result[f"{key}_previous"] = field.get("previousValue")
        result[f"{key}_change_pct"] = field.get("change")

    for key in ["open", "highest", "lowest", "close"]:
        field = usd.get(key, {})
        result[f"price_{key}"] = field.get("currentValue")

    for key in ["transactions", "buys", "sells", "traders", "buyers", "sellers"]:
        field = non_currency.get(key, {})
        result[f"{key}_current"] = field.get("currentValue")
        result[f"{key}_previous"] = field.get("previousValue")
        result[f"{key}_change_pct"] = field.get("change")

    return result


def get_pair_stats(
    client: CodexClient,
    pair_address: str,
    network_id: int,
    token_of_interest: str = "token0",
) -> dict:
    """Get multi-timeframe statistics for a trading pair.

    Returns a dict with keys: day1, week1, day30, each containing
    flat dicts of metrics.
    """
    variables = {
        "pairAddress": pair_address,
        "networkId": network_id,
        "tokenOfInterest": token_of_interest,
        "statsType": STATS_TYPE,
    }

    data = client.query(GET_DETAILED_PAIR_STATS_QUERY, variables)
    stats = data.get("getDetailedPairStats", {})

    return {
        "pair_address": stats.get("pairAddress"),
        "network_id": stats.get("networkId"),
        "day1": _extract_timeframe(stats.get("stats_day1")),
        "week1": _extract_timeframe(stats.get("stats_week1")),
        "day30": _extract_timeframe(stats.get("stats_day30")),
    }
