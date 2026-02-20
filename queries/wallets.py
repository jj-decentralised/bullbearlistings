"""Wallet discovery queries using filterWallets."""

import pandas as pd

from codex_client import CodexClient


FILTER_WALLETS_QUERY = """
query FilterWallets(
    $limit: Int,
    $minProfitUsd: String,
    $minWinRate: Float,
    $maxScammerScore: Float,
    $rankingAttribute: WalletRankingAttribute,
    $rankingDirection: RankingDirection
) {
    filterWallets(input: {
        filters: {
            realizedProfitUsd1w: { gt: $minProfitUsd }
            winRate: { gt: $minWinRate }
            scammerScore: { lte: $maxScammerScore }
        }
        rankings: {
            attribute: $rankingAttribute
            direction: $rankingDirection
        }
        limit: $limit
    }) {
        results {
            walletAddress
            realizedProfitUsd1w
            realizedProfitPercentage1w
            winRate
            swapCount1w
            averageProfitUsdPerTrade1w
            labels
        }
    }
}
"""


def get_profitable_wallets(
    client: CodexClient,
    min_profit_usd: float = 5000,
    min_win_rate: float = 0.6,
    max_scammer_score: float = 40,
    limit: int = 50,
) -> pd.DataFrame:
    """Find consistently profitable wallets.

    Filters for wallets with high win rates, positive PnL, and low scam scores.
    """
    variables = {
        "limit": limit,
        "minProfitUsd": str(min_profit_usd),
        "minWinRate": min_win_rate,
        "maxScammerScore": max_scammer_score,
        "rankingAttribute": "realizedProfitPercentage1w",
        "rankingDirection": "DESC",
    }

    data = client.query(FILTER_WALLETS_QUERY, variables)
    results = data.get("filterWallets", {}).get("results", [])

    if not results:
        return pd.DataFrame()

    rows = []
    for r in results:
        labels = r.get("labels") or []
        rows.append(
            {
                "wallet_address": r.get("walletAddress"),
                "profit_usd_1w": r.get("realizedProfitUsd1w"),
                "profit_pct_1w": r.get("realizedProfitPercentage1w"),
                "win_rate": r.get("winRate"),
                "swap_count_1w": r.get("swapCount1w"),
                "avg_profit_per_trade_1w": r.get("averageProfitUsdPerTrade1w"),
                "labels": ", ".join(str(l) for l in labels) if labels else "",
            }
        )

    return pd.DataFrame(rows)
