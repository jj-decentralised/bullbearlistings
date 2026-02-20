"""Solana vs Ethereum Meme Coin Ecosystem Comparison."""

import time

import pandas as pd
import numpy as np
from tabulate import tabulate

from codex_client import CodexClient
from config import SOLANA, ETHEREUM, NETWORK_NAMES, OUTPUT_DIR
from queries.tokens import get_trending_meme_coins, get_top_volume_tokens
from charts.plots import plot_network_comparison


def _compute_network_stats(df: pd.DataFrame) -> dict:
    """Compute aggregate statistics for one network's tokens."""
    if df.empty:
        return {}

    now = int(time.time())

    vol = pd.to_numeric(df["buy_volume_24h"], errors="coerce").fillna(0) + pd.to_numeric(
        df["sell_volume_24h"], errors="coerce"
    ).fillna(0)
    liq = pd.to_numeric(df["liquidity"], errors="coerce").fillna(0)
    holders = pd.to_numeric(df["holders"], errors="coerce").fillna(0)
    mcap = pd.to_numeric(df["circulating_mcap"], errors="coerce").fillna(0)
    created = pd.to_numeric(df["created_at"], errors="coerce").fillna(now)
    age_days = (now - created) / 86400

    price_chg = pd.to_numeric(df["price_change_24h"], errors="coerce").fillna(0)
    buy_count = pd.to_numeric(df["buy_count_24h"], errors="coerce").fillna(0)
    sell_count = pd.to_numeric(df["sell_count_24h"], errors="coerce").fillna(0)
    total_count = buy_count + sell_count
    buy_sell_ratio = (buy_count / sell_count.clip(lower=1)).median()

    return {
        "token_count": len(df),
        "median_volume_24h": round(vol.median(), 2),
        "mean_volume_24h": round(vol.mean(), 2),
        "total_volume_24h": round(vol.sum(), 2),
        "median_liquidity": round(liq.median(), 2),
        "mean_liquidity": round(liq.mean(), 2),
        "median_holders": int(holders.median()),
        "mean_holders": int(holders.mean()),
        "median_mcap": round(mcap.median(), 2),
        "median_age_days": round(age_days.median(), 1),
        "mean_age_days": round(age_days.mean(), 1),
        "positive_24h_pct": round((price_chg > 0).sum() / len(df) * 100, 1),
        "median_price_change_24h": round(price_chg.median(), 2),
        "median_buy_sell_ratio": round(buy_sell_ratio, 2),
        "median_txn_count_24h": int(total_count.median()),
    }


def run_network_comparison(
    client: CodexClient,
    limit: int = 100,
    generate_charts: bool = True,
) -> pd.DataFrame:
    """Compare Solana and Ethereum meme coin ecosystems side by side."""

    network_data = {}

    for net_id in [SOLANA, ETHEREUM]:
        net_name = NETWORK_NAMES[net_id]
        print(f"\n[Compare] Fetching {net_name} tokens...")

        trending = get_trending_meme_coins(client, net_id, limit=limit)
        volume = get_top_volume_tokens(client, net_id, limit=limit)

        frames = [f for f in [trending, volume] if not f.empty]
        if not frames:
            print(f"  No data for {net_name}")
            network_data[net_name] = pd.DataFrame()
            continue

        combined = pd.concat(frames, ignore_index=True)
        combined = combined.drop_duplicates(subset=["address"])
        network_data[net_name] = combined
        print(f"  {len(combined)} unique tokens")

    # Compute stats
    stats = {}
    for name, df in network_data.items():
        stats[name] = _compute_network_stats(df)

    # Build comparison DataFrame
    all_metrics = set()
    for s in stats.values():
        all_metrics.update(s.keys())

    rows = []
    for metric in sorted(all_metrics):
        row = {"metric": metric}
        for name in ["Solana", "Ethereum"]:
            row[name] = stats.get(name, {}).get(metric, "N/A")
        rows.append(row)

    comparison_df = pd.DataFrame(rows)

    # Save CSV
    csv_path = OUTPUT_DIR / "network_comparison.csv"
    comparison_df.to_csv(csv_path, index=False)
    print(f"\n[Compare] Saved to {csv_path}")

    # Display
    print("\n" + tabulate(comparison_df, headers="keys", tablefmt="simple", showindex=False))

    # Chart
    if generate_charts:
        chart_metrics = {
            "Median Volume 24h": {
                "Solana": stats.get("Solana", {}).get("median_volume_24h", 0),
                "Ethereum": stats.get("Ethereum", {}).get("median_volume_24h", 0),
            },
            "Median Liquidity": {
                "Solana": stats.get("Solana", {}).get("median_liquidity", 0),
                "Ethereum": stats.get("Ethereum", {}).get("median_liquidity", 0),
            },
            "Median Holders": {
                "Solana": stats.get("Solana", {}).get("median_holders", 0),
                "Ethereum": stats.get("Ethereum", {}).get("median_holders", 0),
            },
            "Median MCap": {
                "Solana": stats.get("Solana", {}).get("median_mcap", 0),
                "Ethereum": stats.get("Ethereum", {}).get("median_mcap", 0),
            },
            "% Positive 24h": {
                "Solana": stats.get("Solana", {}).get("positive_24h_pct", 0),
                "Ethereum": stats.get("Ethereum", {}).get("positive_24h_pct", 0),
            },
        }
        plot_network_comparison(chart_metrics)

    return comparison_df
