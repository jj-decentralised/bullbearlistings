"""OHLCV bar chart data queries using getBars."""

import pandas as pd

from codex_client import CodexClient
from config import STATS_TYPE, MAX_BARS_COUNTBACK, six_months_ago, now_ts


GET_BARS_QUERY = """
query GetBars(
    $symbol: String!,
    $from: Int!,
    $to: Int!,
    $resolution: String!,
    $statsType: TokenPairStatisticsType,
    $removeLeadingNullValues: Boolean,
    $removeEmptyBars: Boolean,
    $countback: Int
) {
    getBars(
        symbol: $symbol
        from: $from
        to: $to
        resolution: $resolution
        statsType: $statsType
        removeLeadingNullValues: $removeLeadingNullValues
        removeEmptyBars: $removeEmptyBars
        countback: $countback
    ) {
        o
        h
        l
        c
        t
        volume
        buyers
        sellers
        buys
        sells
        buyVolume
        sellVolume
        liquidity
        traders
        transactions
        s
    }
}
"""


def get_daily_bars(
    client: CodexClient,
    token_address: str,
    network_id: int,
    from_ts: int | None = None,
    to_ts: int | None = None,
) -> pd.DataFrame:
    """Fetch daily OHLCV bars for a token.

    Returns DataFrame with columns: timestamp, open, high, low, close, volume,
    buyers, sellers, buys, sells, buy_volume, sell_volume, liquidity, traders,
    transactions.
    """
    symbol = f"{token_address}:{network_id}"
    variables = {
        "symbol": symbol,
        "from": from_ts or six_months_ago(),
        "to": to_ts or now_ts(),
        "resolution": "1D",
        "statsType": STATS_TYPE,
        "removeLeadingNullValues": True,
        "removeEmptyBars": True,
        "countback": MAX_BARS_COUNTBACK,
    }

    data = client.query(GET_BARS_QUERY, variables)
    bars = data.get("getBars", {})

    if not bars or bars.get("s") != "ok":
        return pd.DataFrame()

    timestamps = bars.get("t", [])
    if not timestamps:
        return pd.DataFrame()

    df = pd.DataFrame(
        {
            "timestamp": timestamps,
            "open": bars.get("o", []),
            "high": bars.get("h", []),
            "low": bars.get("l", []),
            "close": bars.get("c", []),
            "volume": [float(v) if v else 0 for v in (bars.get("volume") or [])],
            "buyers": bars.get("buyers", []),
            "sellers": bars.get("sellers", []),
            "buys": bars.get("buys", []),
            "sells": bars.get("sells", []),
            "buy_volume": [
                float(v) if v else 0 for v in (bars.get("buyVolume") or [])
            ],
            "sell_volume": [
                float(v) if v else 0 for v in (bars.get("sellVolume") or [])
            ],
            "liquidity": [
                float(v) if v else 0 for v in (bars.get("liquidity") or [])
            ],
            "traders": bars.get("traders", []),
            "transactions": bars.get("transactions", []),
        }
    )

    df["date"] = pd.to_datetime(df["timestamp"], unit="s")
    return df


def get_hourly_bars(
    client: CodexClient,
    token_address: str,
    network_id: int,
    from_ts: int | None = None,
    to_ts: int | None = None,
) -> pd.DataFrame:
    """Fetch hourly OHLCV bars (useful for shorter time windows)."""
    symbol = f"{token_address}:{network_id}"
    variables = {
        "symbol": symbol,
        "from": from_ts or (now_ts() - 7 * 24 * 3600),
        "to": to_ts or now_ts(),
        "resolution": "60",
        "statsType": STATS_TYPE,
        "removeLeadingNullValues": True,
        "removeEmptyBars": True,
        "countback": MAX_BARS_COUNTBACK,
    }

    data = client.query(GET_BARS_QUERY, variables)
    bars = data.get("getBars", {})

    if not bars or bars.get("s") != "ok":
        return pd.DataFrame()

    timestamps = bars.get("t", [])
    if not timestamps:
        return pd.DataFrame()

    df = pd.DataFrame(
        {
            "timestamp": timestamps,
            "open": bars.get("o", []),
            "high": bars.get("h", []),
            "low": bars.get("l", []),
            "close": bars.get("c", []),
            "volume": [float(v) if v else 0 for v in (bars.get("volume") or [])],
            "buy_volume": [
                float(v) if v else 0 for v in (bars.get("buyVolume") or [])
            ],
            "sell_volume": [
                float(v) if v else 0 for v in (bars.get("sellVolume") or [])
            ],
        }
    )

    df["date"] = pd.to_datetime(df["timestamp"], unit="s")
    return df
