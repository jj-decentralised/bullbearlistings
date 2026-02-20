"""Volume/Liquidity Anomaly Detection — identify potential manipulation."""

import pandas as pd
import numpy as np
from tabulate import tabulate

from codex_client import CodexClient
from config import OUTPUT_DIR
from charts.plots import plot_volume_liquidity_scatter


ANOMALY_THRESHOLD = 10.0  # Volume > 10x liquidity is suspicious


def run_volume_liquidity_analysis(
    client: CodexClient,
    scan_df: pd.DataFrame,
    generate_charts: bool = True,
) -> pd.DataFrame:
    """Detect volume/liquidity ratio anomalies.

    Uses data already in scan_df (no additional API calls needed).
    Flags tokens where 24h volume vastly exceeds liquidity.
    """
    if scan_df.empty:
        print("[Anomalies] No scan data provided.")
        return pd.DataFrame()

    df = scan_df.copy()

    # Calculate total volume and ratio
    buy_vol = pd.to_numeric(df["buy_volume_24h"], errors="coerce").fillna(0)
    sell_vol = pd.to_numeric(df["sell_volume_24h"], errors="coerce").fillna(0)
    df["total_volume_24h"] = buy_vol + sell_vol

    liq = pd.to_numeric(df["liquidity"], errors="coerce").fillna(0)
    df["vol_liq_ratio"] = (df["total_volume_24h"] / liq.clip(lower=1)).round(2)

    # Buy/sell asymmetry (1.0 = perfectly balanced)
    buy_count = pd.to_numeric(df["buy_count_24h"], errors="coerce").fillna(0)
    sell_count = pd.to_numeric(df["sell_count_24h"], errors="coerce").fillna(0)
    total_txn = buy_count + sell_count
    df["buy_sell_ratio"] = (buy_count / sell_count.clip(lower=1)).round(2)
    df["buy_pct"] = ((buy_count / total_txn.clip(lower=1)) * 100).round(1)

    # Flag anomalies
    df["anomaly"] = df["vol_liq_ratio"] > ANOMALY_THRESHOLD

    # Anomaly score: combines vol/liq ratio with buy/sell asymmetry
    ratio_score = (df["vol_liq_ratio"] / ANOMALY_THRESHOLD * 50).clip(upper=50)
    asymmetry_score = (abs(df["buy_pct"] - 50) / 50 * 50).clip(upper=50)
    df["anomaly_score"] = (ratio_score + asymmetry_score).round(1)

    df = df.sort_values("anomaly_score", ascending=False)

    # Save CSV
    output_cols = [
        "symbol", "name", "address", "network_id",
        "total_volume_24h", "liquidity", "vol_liq_ratio",
        "buy_count_24h", "sell_count_24h", "buy_sell_ratio", "buy_pct",
        "anomaly", "anomaly_score",
    ]
    available = [c for c in output_cols if c in df.columns]
    result = df[available]

    csv_path = OUTPUT_DIR / "volume_liquidity_anomalies.csv"
    result.to_csv(csv_path, index=False)
    print(f"\n[Anomalies] Saved {len(result)} tokens to {csv_path}")

    anomalies = df[df["anomaly"]]
    print(f"  Flagged {len(anomalies)} anomalies (vol/liq > {ANOMALY_THRESHOLD}x)")

    if not anomalies.empty:
        print("\n  Top anomalies:")
        for _, r in anomalies.head(10).iterrows():
            print(
                f"    {r['symbol']}: vol/liq={r['vol_liq_ratio']}x, "
                f"buy%={r['buy_pct']}%, score={r['anomaly_score']}"
            )

    if generate_charts:
        plot_volume_liquidity_scatter(df)

    print("\n" + tabulate(
        result[["symbol", "vol_liq_ratio", "buy_pct", "anomaly", "anomaly_score"]].head(20),
        headers="keys", tablefmt="simple", showindex=False,
    ))

    return result
