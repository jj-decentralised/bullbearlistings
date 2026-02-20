"""Chart generation utilities for meme coin analysis.

All charts use a dark theme for readability and consistent crypto aesthetic.
Charts are saved as PNG to the output directory.
"""

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd
import numpy as np
from pathlib import Path

from config import OUTPUT_DIR

# Global dark style
plt.style.use("dark_background")

COLORS = {
    "green": "#00ff88",
    "red": "#ff4444",
    "blue": "#4488ff",
    "yellow": "#ffcc00",
    "purple": "#cc44ff",
    "orange": "#ff8844",
    "cyan": "#00cccc",
    "white": "#eeeeee",
    "gray": "#666666",
}


def _save(fig, filename: str):
    """Save figure to output directory."""
    path = OUTPUT_DIR / filename
    fig.savefig(path, dpi=150, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"  Chart saved: {path}")
    return path


def plot_trending_bar(df: pd.DataFrame, filename: str = "trending_tokens.png") -> Path:
    """Horizontal bar chart of top trending tokens by volume."""
    if df.empty:
        return None

    top = df.head(30).sort_values("buy_volume_24h", ascending=True)

    fig, ax = plt.subplots(figsize=(12, 10))
    fig.set_facecolor("#1a1a2e")
    ax.set_facecolor("#1a1a2e")

    labels = [f"{row['symbol']}" for _, row in top.iterrows()]
    buy_vol = pd.to_numeric(top["buy_volume_24h"], errors="coerce").fillna(0)
    sell_vol = pd.to_numeric(top["sell_volume_24h"], errors="coerce").fillna(0)

    y = range(len(labels))
    ax.barh(y, buy_vol, color=COLORS["green"], alpha=0.8, label="Buy Volume")
    ax.barh(y, sell_vol, left=buy_vol, color=COLORS["red"], alpha=0.8, label="Sell Volume")

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8)
    ax.set_xlabel("24h Volume (USD)")
    ax.set_title("Top Trending Meme Coins — 24h Volume", fontsize=14, fontweight="bold")
    ax.legend()
    ax.grid(axis="x", alpha=0.2)

    return _save(fig, filename)


def plot_token_price_history(
    df: pd.DataFrame, token_name: str, filename: str | None = None
) -> Path:
    """Line chart of token price with volume bars."""
    if df.empty:
        return None

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 8), height_ratios=[3, 1], sharex=True)
    fig.set_facecolor("#1a1a2e")

    for ax in [ax1, ax2]:
        ax.set_facecolor("#1a1a2e")

    ax1.plot(df["date"], df["close"], color=COLORS["cyan"], linewidth=1.5)
    ax1.fill_between(df["date"], df["low"], df["high"], alpha=0.15, color=COLORS["cyan"])
    ax1.set_ylabel("Price (USD)")
    ax1.set_title(f"{token_name} — Price History", fontsize=14, fontweight="bold")
    ax1.grid(alpha=0.2)

    ax2.bar(df["date"], df["volume"], color=COLORS["blue"], alpha=0.6, width=0.8)
    ax2.set_ylabel("Volume (USD)")
    ax2.set_xlabel("Date")
    ax2.grid(alpha=0.2)
    ax2.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))

    fname = filename or f"price_{token_name.replace(' ', '_').lower()}.png"
    return _save(fig, fname)


def plot_lifecycle_distribution(
    data: dict, filename: str = "lifecycle_distribution.png"
) -> Path:
    """Pie chart of token lifecycle phase distribution."""
    if not data:
        return None

    labels = list(data.keys())
    sizes = list(data.values())
    colors = [COLORS["green"], COLORS["red"], COLORS["blue"], COLORS["gray"], COLORS["purple"]]

    fig, ax = plt.subplots(figsize=(10, 8))
    fig.set_facecolor("#1a1a2e")
    ax.set_facecolor("#1a1a2e")

    wedges, texts, autotexts = ax.pie(
        sizes,
        labels=labels,
        colors=colors[: len(labels)],
        autopct="%1.1f%%",
        startangle=140,
        textprops={"color": COLORS["white"]},
    )
    for text in autotexts:
        text.set_fontweight("bold")

    ax.set_title(
        "Meme Coin Lifecycle Distribution", fontsize=14, fontweight="bold", color=COLORS["white"]
    )

    return _save(fig, filename)


def plot_network_comparison(
    comparison_data: dict, filename: str = "network_comparison.png"
) -> Path:
    """Grouped bar chart comparing Solana vs Ethereum metrics."""
    if not comparison_data:
        return None

    metrics = list(comparison_data.keys())
    sol_vals = [comparison_data[m].get("Solana", 0) for m in metrics]
    eth_vals = [comparison_data[m].get("Ethereum", 0) for m in metrics]

    x = np.arange(len(metrics))
    width = 0.35

    fig, ax = plt.subplots(figsize=(14, 8))
    fig.set_facecolor("#1a1a2e")
    ax.set_facecolor("#1a1a2e")

    ax.bar(x - width / 2, sol_vals, width, label="Solana", color=COLORS["purple"])
    ax.bar(x + width / 2, eth_vals, width, label="Ethereum", color=COLORS["blue"])

    ax.set_xticks(x)
    ax.set_xticklabels(metrics, rotation=30, ha="right")
    ax.set_title(
        "Solana vs Ethereum — Meme Coin Ecosystem Comparison",
        fontsize=14,
        fontweight="bold",
    )
    ax.legend()
    ax.grid(axis="y", alpha=0.2)

    return _save(fig, filename)


def plot_volume_liquidity_scatter(
    df: pd.DataFrame, filename: str = "volume_liquidity_scatter.png"
) -> Path:
    """Scatter plot of volume vs liquidity with anomaly threshold."""
    if df.empty:
        return None

    fig, ax = plt.subplots(figsize=(12, 8))
    fig.set_facecolor("#1a1a2e")
    ax.set_facecolor("#1a1a2e")

    vol = pd.to_numeric(df["total_volume_24h"], errors="coerce").fillna(0)
    liq = pd.to_numeric(df["liquidity"], errors="coerce").fillna(0)

    normal_mask = df.get("anomaly", False) == False
    anomaly_mask = df.get("anomaly", False) == True

    if normal_mask.any():
        ax.scatter(liq[normal_mask], vol[normal_mask], c=COLORS["blue"], alpha=0.6, s=30, label="Normal")
    if anomaly_mask.any():
        ax.scatter(liq[anomaly_mask], vol[anomaly_mask], c=COLORS["red"], alpha=0.8, s=50, label="Anomaly", marker="x")

    # Threshold line: volume = 10x liquidity
    max_liq = liq.max() if liq.max() > 0 else 1e6
    threshold_x = np.linspace(0, max_liq, 100)
    ax.plot(threshold_x, threshold_x * 10, "--", color=COLORS["yellow"], alpha=0.6, label="10x Threshold")

    ax.set_xlabel("Liquidity (USD)")
    ax.set_ylabel("24h Volume (USD)")
    ax.set_title("Volume vs Liquidity — Anomaly Detection", fontsize=14, fontweight="bold")
    ax.legend()
    ax.grid(alpha=0.2)
    ax.set_xscale("log")
    ax.set_yscale("log")

    return _save(fig, filename)


def plot_whale_activity(
    df: pd.DataFrame, filename: str = "whale_activity.png"
) -> Path:
    """Scatter plot of whale concentration vs price performance."""
    if df.empty:
        return None

    fig, ax = plt.subplots(figsize=(12, 8))
    fig.set_facecolor("#1a1a2e")
    ax.set_facecolor("#1a1a2e")

    whale_pct = pd.to_numeric(df.get("top_wallet_volume_pct", 0), errors="coerce").fillna(0)
    price_chg = pd.to_numeric(df.get("price_change_24h", 0), errors="coerce").fillna(0)

    colors_arr = [COLORS["red"] if p > 50 else COLORS["green"] for p in whale_pct]
    ax.scatter(whale_pct, price_chg, c=colors_arr, alpha=0.7, s=40)

    ax.axvline(x=50, color=COLORS["yellow"], linestyle="--", alpha=0.5, label="50% threshold")
    ax.axhline(y=0, color=COLORS["gray"], linestyle="-", alpha=0.3)

    ax.set_xlabel("Top Wallet Volume Concentration (%)")
    ax.set_ylabel("24h Price Change (%)")
    ax.set_title("Whale Concentration vs Price Performance", fontsize=14, fontweight="bold")
    ax.legend()
    ax.grid(alpha=0.2)

    return _save(fig, filename)


def plot_smart_money_picks(
    df: pd.DataFrame, filename: str = "smart_money_picks.png"
) -> Path:
    """Bar chart of tokens by smart wallet count."""
    if df.empty:
        return None

    top = df.head(20).sort_values("smart_wallet_count", ascending=True)

    fig, ax = plt.subplots(figsize=(12, 8))
    fig.set_facecolor("#1a1a2e")
    ax.set_facecolor("#1a1a2e")

    ax.barh(
        range(len(top)),
        top["smart_wallet_count"],
        color=COLORS["green"],
        alpha=0.8,
    )
    ax.set_yticks(range(len(top)))
    ax.set_yticklabels(top.get("symbol", top.index), fontsize=9)
    ax.set_xlabel("Number of Smart Wallets")
    ax.set_title("Smart Money Consensus Picks", fontsize=14, fontweight="bold")
    ax.grid(axis="x", alpha=0.2)

    return _save(fig, filename)
