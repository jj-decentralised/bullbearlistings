"""Token discovery queries using filterTokens."""

import pandas as pd

from codex_client import CodexClient
from config import SOLANA, ETHEREUM, STATS_TYPE, MAX_FILTER_TOKENS, six_months_ago


FILTER_TOKENS_QUERY = """
query FilterTokens(
    $networkId: [Int!],
    $limit: Int,
    $rankingAttribute: TokenRankingAttribute,
    $rankingDirection: RankingDirection,
    $minVolume: String,
    $minLiquidity: String,
    $createdAfter: Int,
    $statsType: TokenPairStatisticsType
) {
    filterTokens(
        filters: {
            network: $networkId
            buyVolume24: { gt: $minVolume }
            liquidity: { gt: $minLiquidity }
            createdAt: { gt: $createdAfter }
        }
        rankings: {
            attribute: $rankingAttribute
            direction: $rankingDirection
        }
        limit: $limit
        statsType: $statsType
    ) {
        results {
            buyVolume24
            sellVolume24
            txnCount24
            priceUSD
            liquidity
            marketCap
            circulatingMarketCap
            holders
            createdAt
            priceChange24
            priceChange1
            priceChange4
            priceChange12
            highPrice24
            lowPrice24
            buyCount24
            sellCount24
            walletAgeAvg
            walletAgeStd
            token {
                info {
                    address
                    name
                    symbol
                    imageThumbUrl
                }
                createdAt
                creatorAddress
                createTransactionHash
            }
            pair {
                address
            }
            exchanges {
                name
            }
        }
    }
}
"""


def _parse_token_results(data: dict) -> list[dict]:
    """Flatten filterTokens results into a list of dicts."""
    results = data.get("filterTokens", {}).get("results", [])
    rows = []
    for r in results:
        token_info = r.get("token", {}).get("info", {})
        pair = r.get("pair") or {}
        exchanges = r.get("exchanges") or []
        rows.append(
            {
                "address": token_info.get("address"),
                "name": token_info.get("name"),
                "symbol": token_info.get("symbol"),
                "price_usd": r.get("priceUSD"),
                "market_cap": r.get("marketCap"),
                "circulating_mcap": r.get("circulatingMarketCap"),
                "liquidity": r.get("liquidity"),
                "holders": r.get("holders"),
                "created_at": r.get("createdAt"),
                "buy_volume_24h": r.get("buyVolume24"),
                "sell_volume_24h": r.get("sellVolume24"),
                "txn_count_24h": r.get("txnCount24"),
                "buy_count_24h": r.get("buyCount24"),
                "sell_count_24h": r.get("sellCount24"),
                "price_change_1h": r.get("priceChange1"),
                "price_change_4h": r.get("priceChange4"),
                "price_change_12h": r.get("priceChange12"),
                "price_change_24h": r.get("priceChange24"),
                "high_price_24h": r.get("highPrice24"),
                "low_price_24h": r.get("lowPrice24"),
                "wallet_age_avg": r.get("walletAgeAvg"),
                "wallet_age_std": r.get("walletAgeStd"),
                "pair_address": pair.get("address"),
                "creator_address": r.get("token", {}).get("creatorAddress"),
                "exchanges": ", ".join(e.get("name", "") for e in exchanges),
            }
        )
    return rows


def get_trending_meme_coins(
    client: CodexClient,
    network_id: int = SOLANA,
    limit: int = MAX_FILTER_TOKENS,
    min_volume: str = "1000",
    min_liquidity: str = "500",
) -> pd.DataFrame:
    """Get trending meme coins ranked by trendingScore24."""
    variables = {
        "networkId": [network_id],
        "limit": min(limit, MAX_FILTER_TOKENS),
        "rankingAttribute": "trendingScore24",
        "rankingDirection": "DESC",
        "minVolume": min_volume,
        "minLiquidity": min_liquidity,
        "createdAfter": six_months_ago(),
        "statsType": STATS_TYPE,
    }
    data = client.query(FILTER_TOKENS_QUERY, variables)
    rows = _parse_token_results(data)
    df = pd.DataFrame(rows)
    df["network_id"] = network_id
    return df


def get_top_volume_tokens(
    client: CodexClient,
    network_id: int = SOLANA,
    limit: int = MAX_FILTER_TOKENS,
    min_liquidity: str = "500",
) -> pd.DataFrame:
    """Get meme coins ranked by 24h volume."""
    variables = {
        "networkId": [network_id],
        "limit": min(limit, MAX_FILTER_TOKENS),
        "rankingAttribute": "volume24",
        "rankingDirection": "DESC",
        "minVolume": "0",
        "minLiquidity": min_liquidity,
        "createdAfter": six_months_ago(),
        "statsType": STATS_TYPE,
    }
    data = client.query(FILTER_TOKENS_QUERY, variables)
    rows = _parse_token_results(data)
    df = pd.DataFrame(rows)
    df["network_id"] = network_id
    return df


def get_recently_launched(
    client: CodexClient,
    network_id: int = SOLANA,
    limit: int = MAX_FILTER_TOKENS,
    min_volume: str = "500",
    min_liquidity: str = "200",
) -> pd.DataFrame:
    """Get recently launched tokens sorted by creation date."""
    variables = {
        "networkId": [network_id],
        "limit": min(limit, MAX_FILTER_TOKENS),
        "rankingAttribute": "createdAt",
        "rankingDirection": "DESC",
        "minVolume": min_volume,
        "minLiquidity": min_liquidity,
        "createdAfter": six_months_ago(),
        "statsType": STATS_TYPE,
    }
    data = client.query(FILTER_TOKENS_QUERY, variables)
    rows = _parse_token_results(data)
    df = pd.DataFrame(rows)
    df["network_id"] = network_id
    return df
