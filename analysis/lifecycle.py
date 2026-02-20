"""Token Lifecycle Classification — categorize meme coins by their price trajectory."""

import time

import pandas as pd
import numpy as np
from tabulate import tabulate

from codex_client import CodexClient
from config import OUTPUT_DIR
from queries.bars import get_daily_bars
from charts.plots import plot_lifecycle_distribution, plot_token_price_history


LIFECYCLE_PHASES = {
    "Rocket": "Price within 20% of ATH, <30 days old",
    "Pumped & Dumped": ">80% drawdown from ATH, volume collapsed",
    "Steady": "Maintained >50% of ATH, consistent volume",
    "Dead": ">95% drawdown, near-zero volume for >14 days",
    "Phoenix": "Recovered >50% after >70% drawdown",
}


def _classify_token(bars_df: pd.DataFrame, created_at: int | None) -> dict:
    """Classify a token into a lifecycle phase based on its price history."""
    if bars_df.empty or len(bars_df) < 2:
        return {"phase": "Unknown", "metrics": {}}

    close = bars_df["close"].astype(float)
    volume = bars_df["volume"].astype(float)
    now = int(time.time())

    ath = close.max()
    ath_idx = close.idxmax()
    ath_date = bars_df.loc[ath_idx, "date"] if ath_idx in bars_df.index else None
    current_price = close.iloc[-1]
    drawdown_pct = ((ath - current_price) / ath * 100) if ath > 0 else 0

    age_days = (now - (created_at or 0)) / 86400 if created_at else len(bars_df)

    # Volume analysis — is volume dying?
    recent_vol = volume.tail(14).mean()
    peak_vol = volume.max()
    vol_ratio = recent_vol / peak_vol if peak_vol > 0 else 0

    # Post-ATH recovery check
    if ath_idx is not None and ath_idx < len(bars_df) - 1:
        post_ath = close.iloc[ath_idx:]
        trough_after_ath = post_ath.min()
        trough_drawdown = ((ath - trough_after_ath) / ath * 100) if ath > 0 else 0
        recovery_from_trough = (
            ((current_price - trough_after_ath) / trough_after_ath * 100)
            if trough_after_ath > 0
            else 0
        )
    else:
        trough_drawdown = 0
        recovery_from_trough = 0

    # Classification logic
    if drawdown_pct <= 20 and age_days < 30:
        phase = "Rocket"
    elif trough_drawdown > 70 and recovery_from_trough > 50:
        phase = "Phoenix"
    elif drawdown_pct > 95 and vol_ratio < 0.05:
        phase = "Dead"
    elif drawdown_pct > 80 and vol_ratio < 0.15:
        phase = "Pumped & Dumped"
    elif drawdown_pct <= 50 and vol_ratio > 0.2:
        phase = "Steady"
    elif drawdown_pct > 50:
        phase = "Pumped & Dumped"
    else:
        phase = "Steady"

    metrics = {
        "ath": ath,
        "ath_date": str(ath_date) if ath_date is not None else None,
        "current_price": current_price,
        "drawdown_pct": round(drawdown_pct, 1),
        "age_days": round(age_days, 0),
        "vol_ratio": round(vol_ratio, 3),
        "recovery_from_trough": round(recovery_from_trough, 1),
    }

    return {"phase": phase, "metrics": metrics}


def run_lifecycle_analysis(
    client: CodexClient,
    scan_df: pd.DataFrame,
    limit: int = 50,
    generate_charts: bool = True,
) -> pd.DataFrame:
    """Classify tokens from a scan into lifecycle phases.

    Args:
        scan_df: DataFrame from trending_scanner with address, network_id, symbol etc.
        limit: Max tokens to analyze (each requires an API call for bars data).
    """
    tokens = scan_df.head(limit)
    results = []

    print(f"\n[Lifecycle] Analyzing {len(tokens)} tokens...")

    for i, (_, row) in enumerate(tokens.iterrows()):
        symbol = row.get("symbol", "?")
        address = row.get("address")
        net_id = row.get("network_id")
        created_at = row.get("created_at")

        if not address or not net_id:
            continue

        print(f"  [{i + 1}/{len(tokens)}] {symbol}...", end=" ")

        try:
            bars = get_daily_bars(client, address, int(net_id))
            classification = _classify_token(bars, created_at)
            metrics = classification["metrics"]

            results.append(
                {
                    "symbol": symbol,
                    "name": row.get("name"),
                    "address": address,
                    "network_id": net_id,
                    "phase": classification["phase"],
                    "ath": metrics.get("ath"),
                    "current_price": metrics.get("current_price"),
                    "drawdown_pct": metrics.get("drawdown_pct"),
                    "age_days": metrics.get("age_days"),
                    "vol_ratio": metrics.get("vol_ratio"),
                    "bar_count": len(bars),
                }
            )
            print(classification["phase"])

            # Generate individual price chart for interesting tokens
            if generate_charts and classification["phase"] in ("Phoenix", "Rocket") and len(bars) > 5:
                plot_token_price_history(bars, f"{symbol}")

        except Exception as e:
            print(f"error: {e}")
            continue

    if not results:
        print("[Lifecycle] No results.")
        return pd.DataFrame()

    df = pd.DataFrame(results)

    # Save CSV
    csv_path = OUTPUT_DIR / "lifecycle_analysis.csv"
    df.to_csv(csv_path, index=False)
    print(f"\n[Lifecycle] Saved to {csv_path}")

    # Distribution summary
    dist = df["phase"].value_counts().to_dict()
    print("\nPhase Distribution:")
    for phase, count in dist.items():
        pct = count / len(df) * 100
        print(f"  {phase}: {count} ({pct:.1f}%)")

    if generate_charts:
        plot_lifecycle_distribution(dist)

    print("\n" + tabulate(df[["symbol", "phase", "drawdown_pct", "age_days", "vol_ratio"]].head(20),
                          headers="keys", tablefmt="simple", showindex=False))

    return df
