"""Meme Coin Discovery Dashboard — trending token scanner."""

import math
import time

import pandas as pd
from tabulate import tabulate

from codex_client import CodexClient
from config import SOLANA, ETHEREUM, NETWORK_NAMES, OUTPUT_DIR
from queries.tokens import get_trending_meme_coins, get_top_volume_tokens
from charts.plots import plot_trending_bar


def _compute_composite_score(df: pd.DataFrame) -> pd.DataFrame:
    """Add a composite discovery score to the DataFrame.

    Score = volume_24h_rank * holder_factor / age_factor
    Higher is better — fresh, high-volume tokens with many holders rank top.
    """
    df = df.copy()

    vol = pd.to_numeric(df["buy_volume_24h"], errors="coerce").fillna(0) + pd.to_numeric(
        df["sell_volume_24h"], errors="coerce"
    ).fillna(0)
    df["total_volume_24h"] = vol

    holders = pd.to_numeric(df["holders"], errors="coerce").fillna(1).clip(lower=1)
    holder_factor = holders.apply(math.log10)

    now = int(time.time())
    age_seconds = now - pd.to_numeric(df["created_at"], errors="coerce").fillna(now)
    age_days = (age_seconds / 86400).clip(lower=1)
    age_factor = age_days.apply(math.sqrt)

    log_vol = vol.clip(lower=1).apply(math.log10)
    df["composite_score"] = (log_vol * holder_factor / age_factor).round(2)

    return df.sort_values("composite_score", ascending=False)


def run_scan(
    client: CodexClient,
    networks: list[int] | None = None,
    limit: int = 50,
    generate_charts: bool = True,
) -> pd.DataFrame:
    """Discover trending meme coins across specified networks.

    Returns combined DataFrame sorted by composite score.
    Saves CSV and optional chart to output directory.
    """
    networks = networks or [SOLANA, ETHEREUM]
    all_frames = []

    for net_id in networks:
        net_name = NETWORK_NAMES.get(net_id, str(net_id))
        print(f"\n[Scan] Fetching trending tokens on {net_name}...")
        trending = get_trending_meme_coins(client, net_id, limit=limit)
        if not trending.empty:
            print(f"  Found {len(trending)} trending tokens")
            all_frames.append(trending)

        print(f"[Scan] Fetching top volume tokens on {net_name}...")
        volume = get_top_volume_tokens(client, net_id, limit=limit)
        if not volume.empty:
            print(f"  Found {len(volume)} top volume tokens")
            all_frames.append(volume)

    if not all_frames:
        print("[Scan] No tokens found.")
        return pd.DataFrame()

    combined = pd.concat(all_frames, ignore_index=True)
    combined = combined.drop_duplicates(subset=["address", "network_id"])
    combined = _compute_composite_score(combined)

    # Save CSV
    csv_path = OUTPUT_DIR / "trending_meme_coins.csv"
    combined.to_csv(csv_path, index=False)
    print(f"\n[Scan] Saved {len(combined)} tokens to {csv_path}")

    # Summary table
    display_cols = ["symbol", "name", "price_usd", "total_volume_24h", "liquidity", "holders", "composite_score"]
    available = [c for c in display_cols if c in combined.columns]
    print("\n" + tabulate(combined[available].head(20), headers="keys", tablefmt="simple", showindex=False))

    if generate_charts:
        print("\n[Scan] Generating chart...")
        plot_trending_bar(combined)

    return combined
