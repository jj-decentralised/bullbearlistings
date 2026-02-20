"""Smart Money Tracking — find what profitable wallets are trading."""

import pandas as pd
from tabulate import tabulate

from codex_client import CodexClient
from config import OUTPUT_DIR
from queries.wallets import get_profitable_wallets
from charts.plots import plot_smart_money_picks


def run_smart_money_analysis(
    client: CodexClient,
    min_profit_usd: float = 5000,
    min_win_rate: float = 0.6,
    limit: int = 50,
    generate_charts: bool = True,
) -> pd.DataFrame:
    """Find consistently profitable wallets and analyze their activity.

    Step 1: Discover profitable wallets via filterWallets
    Step 2: Report wallet performance metrics
    """
    print(f"\n[Smart Money] Finding profitable wallets (min ${min_profit_usd}, {min_win_rate*100}% win rate)...")

    wallets = get_profitable_wallets(
        client,
        min_profit_usd=min_profit_usd,
        min_win_rate=min_win_rate,
        limit=limit,
    )

    if wallets.empty:
        print("[Smart Money] No profitable wallets found matching criteria.")
        return pd.DataFrame()

    print(f"  Found {len(wallets)} profitable wallets")

    # Sort by profit percentage
    wallets["profit_pct_1w"] = pd.to_numeric(wallets["profit_pct_1w"], errors="coerce")
    wallets["profit_usd_1w"] = pd.to_numeric(wallets["profit_usd_1w"], errors="coerce")
    wallets = wallets.sort_values("profit_usd_1w", ascending=False)

    # Save CSV
    csv_path = OUTPUT_DIR / "smart_money_wallets.csv"
    wallets.to_csv(csv_path, index=False)
    print(f"[Smart Money] Saved to {csv_path}")

    # Summary stats
    print(f"\n  Wallet Performance Summary:")
    print(f"    Total wallets: {len(wallets)}")
    print(f"    Median profit (1w): ${wallets['profit_usd_1w'].median():,.0f}")
    print(f"    Mean win rate: {wallets['win_rate'].astype(float).mean()*100:.1f}%")
    print(f"    Total swaps (1w): {wallets['swap_count_1w'].astype(float).sum():,.0f}")

    # Label distribution
    if "labels" in wallets.columns:
        all_labels = wallets["labels"].str.split(", ").explode()
        label_counts = all_labels[all_labels != ""].value_counts()
        if not label_counts.empty:
            print(f"\n  Wallet Labels:")
            for label, count in label_counts.head(10).items():
                print(f"    {label}: {count}")

    display_cols = ["wallet_address", "profit_usd_1w", "profit_pct_1w", "win_rate", "swap_count_1w", "labels"]
    available = [c for c in display_cols if c in wallets.columns]

    # Truncate wallet addresses for display
    display_df = wallets[available].head(20).copy()
    if "wallet_address" in display_df.columns:
        display_df["wallet_address"] = display_df["wallet_address"].astype(str).str[:12] + "..."

    print("\n" + tabulate(display_df, headers="keys", tablefmt="simple", showindex=False))

    return wallets
