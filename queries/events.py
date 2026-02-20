"""Token event queries using getTokenEvents."""

import pandas as pd

from codex_client import CodexClient
from config import six_months_ago, now_ts


GET_TOKEN_EVENTS_QUERY = """
query GetTokenEvents(
    $address: String!,
    $networkId: Int!,
    $limit: Int,
    $cursor: String,
    $direction: RankingDirection,
    $minUsd: String,
    $fromTimestamp: Int,
    $toTimestamp: Int
) {
    getTokenEvents(
        query: {
            address: $address
            networkId: $networkId
            eventDisplayType: [Buy, Sell]
            eventType: Swap
            priceUsdTotal: { gte: $minUsd }
            timestamp: { from: $fromTimestamp, to: $toTimestamp }
        }
        limit: $limit
        cursor: $cursor
        direction: $direction
    ) {
        items {
            eventDisplayType
            timestamp
            maker
            transactionHash
            token0SwapValueUsd
            token1SwapValueUsd
            data {
                ... on SwapEventData {
                    priceUsd
                    priceUsdTotal
                }
            }
        }
        cursor
    }
}
"""


def _parse_events(data: dict) -> tuple[list[dict], str | None]:
    """Parse event connection into items and next cursor."""
    connection = data.get("getTokenEvents", {})
    items = connection.get("items", [])
    cursor = connection.get("cursor")

    rows = []
    for item in items:
        swap_data = item.get("data", {})
        rows.append(
            {
                "event_type": item.get("eventDisplayType"),
                "timestamp": item.get("timestamp"),
                "maker": item.get("maker"),
                "tx_hash": item.get("transactionHash"),
                "token0_value_usd": item.get("token0SwapValueUsd"),
                "token1_value_usd": item.get("token1SwapValueUsd"),
                "price_usd": swap_data.get("priceUsd"),
                "total_usd": swap_data.get("priceUsdTotal"),
            }
        )
    return rows, cursor


def get_large_trades(
    client: CodexClient,
    token_address: str,
    network_id: int,
    min_usd: float = 10000,
    limit: int = 100,
) -> pd.DataFrame:
    """Get large trades (whale transactions) for a token.

    Fetches trades above min_usd threshold, paginating if needed.
    """
    all_rows = []

    def build_query(cursor):
        variables = {
            "address": token_address,
            "networkId": network_id,
            "limit": min(limit, 100),
            "direction": "DESC",
            "minUsd": str(min_usd),
            "fromTimestamp": six_months_ago(),
            "toTimestamp": now_ts(),
        }
        if cursor:
            variables["cursor"] = cursor
        return GET_TOKEN_EVENTS_QUERY, variables

    rows = client.paginate(build_query, _parse_events, max_pages=5)
    all_rows.extend(rows)

    if not all_rows:
        return pd.DataFrame()

    df = pd.DataFrame(all_rows)
    df["date"] = pd.to_datetime(df["timestamp"], unit="s")
    return df


def get_token_swaps(
    client: CodexClient,
    token_address: str,
    network_id: int,
    from_ts: int | None = None,
    to_ts: int | None = None,
    limit: int = 100,
) -> pd.DataFrame:
    """Get recent swaps for a token (all sizes)."""
    variables = {
        "address": token_address,
        "networkId": network_id,
        "limit": min(limit, 100),
        "direction": "DESC",
        "minUsd": "0",
        "fromTimestamp": from_ts or six_months_ago(),
        "toTimestamp": to_ts or now_ts(),
    }

    data = client.query(GET_TOKEN_EVENTS_QUERY, variables)
    rows, _ = _parse_events(data)

    if not rows:
        return pd.DataFrame()

    df = pd.DataFrame(rows)
    df["date"] = pd.to_datetime(df["timestamp"], unit="s")
    return df
