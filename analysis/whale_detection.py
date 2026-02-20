"""Whale & Insider Detection — identify manipulation patterns."""

import pandas as pd
import numpy as np
from tabulate import tabulate

from codex_client import CodexClient
from config import OUTPUT_DIR
from queries.events import get_large_trades
from charts.plots import plot_whale_activity


def _analyze_whale_concentration(trades_df: pd.DataFrame) -> dict:
    """Calculate whale concentration metrics from trade data."""
    if trades_df.empty:
        return {"top_wallet_volume_pct": 0, "unique_whales": 0, "total_whale_volume": 0}

    total_usd = pd.to_numeric(trades_df["total_usd"], errors="coerce").fillna(0)
    trades_df = trades_df.copy()
    trades_df["total_usd_num"] = total_usd

    wallet_volume = trades_df.groupby("maker")["total_usd_num"].sum().sort_values(ascending=False)
    total_volume = wallet_volume.sum()

    if total_volume == 0:
        return {"top_wallet_volume_pct": 0, "unique_whales": 0, "total_whale_volume": 0}

    top_5_volume = wallet_volume.head(5).sum()
    top_10_volume = wallet_volume.head(10).sum()

    return {
        "unique_whales": len(wallet_volume),
        "total_whale_volume": round(total_volume, 2),
        "top_5_volume_pct": round(top_5_volume / total_volume * 100, 1),
        "top_10_volume_pct": round(top_10_volume / total_volume * 100, 1),
        "top_wallet_volume_pct": round(top_5_volume / total_volume * 100, 1),
        "largest_single_wallet_pct": round(
            wallet_volume.iloc[0] / total_volume * 100, 1
        ) if len(wallet_volume) > 0 else 0,
    }


def _compute_risk_score(metrics: dict) -> float:
    """Compute manipulation risk score (0-100)."""
    score = 0

    top_5_pct = metrics.get("top_5_volume_pct", 0)
    if top_5_pct > 70:
        score += 40
    elif top_5_pct > 50:
        score += 25
    elif top_5_pct > 30:
        score += 10

    largest = metrics.get("largest_single_wallet_pct", 0)
    if largest > 40:
        score += 30
    elif largest > 25:
        score += 15
    elif largest > 15:
        score += 5

    unique = metrics.get("unique_whales", 0)
    if unique < 3:
        score += 20
    elif unique < 5:
        score += 10

    return min(score, 100)


def run_whale_detection(
    client: CodexClient,
    scan_df: pd.DataFrame,
    limit: int = 30,
    min_trade_usd: float = 10000,
    generate_charts: bool = True,
) -> pd.DataFrame:
    """Detect whale and insider manipulation patterns.

    For each token in scan_df, fetch large trades and analyze wallet concentration.
    """
    tokens = scan_df.head(limit)
    results = []

    print(f"\n[Whales] Analyzing whale activity for {len(tokens)} tokens...")

    for i, (_, row) in enumerate(tokens.iterrows()):
        symbol = row.get("symbol", "?")
        address = row.get("address")
        net_id = row.get("network_id")

        if not address or not net_id:
            continue

        print(f"  [{i + 1}/{len(tokens)}] {symbol}...", end=" ")

        try:
            trades = get_large_trades(
                client, address, int(net_id), min_usd=min_trade_usd
            )

            if trades.empty:
                print("no large trades")
                concentration = {"top_wallet_volume_pct": 0, "unique_whales": 0}
            else:
                concentration = _analyze_whale_concentration(trades)
                print(
                    f"{concentration['unique_whales']} whales, "
                    f"top5={concentration.get('top_5_volume_pct', 0)}%"
                )

            risk = _compute_risk_score(concentration)

            results.append(
                {
                    "symbol": symbol,
                    "name": row.get("name"),
                    "address": address,
                    "network_id": net_id,
                    "price_change_24h": row.get("price_change_24h"),
                    "large_trade_count": len(trades),
                    **concentration,
                    "risk_score": risk,
                }
            )

        except Exception as e:
            print(f"error: {e}")
            continue

    if not results:
        print("[Whales] No results.")
        return pd.DataFrame()

    df = pd.DataFrame(results)
    df = df.sort_values("risk_score", ascending=False)

    csv_path = OUTPUT_DIR / "whale_detection.csv"
    df.to_csv(csv_path, index=False)
    print(f"\n[Whales] Saved to {csv_path}")

    # Flag high-risk tokens
    high_risk = df[df["risk_score"] >= 50]
    if not high_risk.empty:
        print(f"\n  WARNING: {len(high_risk)} tokens flagged as HIGH RISK:")
        for _, r in high_risk.iterrows():
            print(f"    {r['symbol']}: risk={r['risk_score']}, top5={r.get('top_5_volume_pct', 'N/A')}%")

    if generate_charts:
        plot_whale_activity(df)

    print("\n" + tabulate(
        df[["symbol", "risk_score", "unique_whales", "top_wallet_volume_pct", "large_trade_count"]].head(15),
        headers="keys", tablefmt="simple", showindex=False,
    ))

    return df
