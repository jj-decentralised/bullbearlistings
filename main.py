#!/usr/bin/env python3
"""Bull Bear Listings — Meme Coin Market Analysis Tool.

Uses the Codex.io GraphQL API to discover, analyze, and visualize
meme coin market data across Solana and Ethereum.

Usage:
    python main.py scan              # Discover trending meme coins
    python main.py lifecycle         # Classify token lifecycle phases
    python main.py whales            # Detect whale/insider manipulation
    python main.py compare           # Compare Solana vs Ethereum ecosystems
    python main.py anomalies         # Find volume/liquidity anomalies
    python main.py smart-money       # Track profitable wallets
    python main.py pe-ps             # Historic PE & PS ratio dashboard
    python main.py full              # Run all analyses
"""

import argparse
import sys

import pandas as pd

from codex_client import CodexClient
from config import SOLANA, ETHEREUM, NETWORK_NAMES, OUTPUT_DIR
from analysis.trending_scanner import run_scan
from analysis.lifecycle import run_lifecycle_analysis
from analysis.whale_detection import run_whale_detection
from analysis.network_compare import run_network_comparison
from analysis.volume_liquidity import run_volume_liquidity_analysis
from analysis.smart_money import run_smart_money_analysis
from analysis.pe_ps_ratios import run_pe_ps_analysis
from financialdatasets_client import FinancialDatasetsClient


def parse_networks(value: str) -> list[int]:
    """Parse network argument into list of network IDs."""
    mapping = {
        "solana": [SOLANA],
        "ethereum": [ETHEREUM],
        "both": [SOLANA, ETHEREUM],
    }
    return mapping.get(value.lower(), [SOLANA, ETHEREUM])


def load_scan_data() -> pd.DataFrame:
    """Load scan results from CSV (produced by the scan command)."""
    csv_path = OUTPUT_DIR / "trending_meme_coins.csv"
    if not csv_path.exists():
        print(f"Error: No scan data found at {csv_path}")
        print("Run 'python main.py scan' first to discover tokens.")
        sys.exit(1)
    return pd.read_csv(csv_path)


def cmd_scan(args, client: CodexClient):
    """Discover trending meme coins."""
    networks = parse_networks(args.network)
    run_scan(client, networks=networks, limit=args.limit, generate_charts=not args.no_charts)


def cmd_lifecycle(args, client: CodexClient):
    """Analyze token lifecycle phases."""
    scan_df = load_scan_data()
    run_lifecycle_analysis(
        client, scan_df, limit=args.limit, generate_charts=not args.no_charts
    )


def cmd_whales(args, client: CodexClient):
    """Detect whale/insider manipulation patterns."""
    scan_df = load_scan_data()
    run_whale_detection(
        client, scan_df, limit=args.limit, generate_charts=not args.no_charts
    )


def cmd_compare(args, client: CodexClient):
    """Compare Solana vs Ethereum meme coin ecosystems."""
    run_network_comparison(
        client, limit=args.limit, generate_charts=not args.no_charts
    )


def cmd_anomalies(args, client: CodexClient):
    """Find volume/liquidity anomalies."""
    scan_df = load_scan_data()
    run_volume_liquidity_analysis(
        client, scan_df, generate_charts=not args.no_charts
    )


def cmd_smart_money(args, client: CodexClient):
    """Track profitable wallet activity."""
    run_smart_money_analysis(
        client, limit=args.limit, generate_charts=not args.no_charts
    )


def cmd_pe_ps(args, client: CodexClient):
    """Historic PE & PS ratio dashboard."""
    tickers = [t.strip().upper() for t in args.tickers.split(",")]
    try:
        fd_client = FinancialDatasetsClient()
    except ValueError as e:
        print(f"Error: {e}")
        print("Create a .env file with: FINANCIAL_DATASETS_API_KEY=your_key_here")
        sys.exit(1)

    run_pe_ps_analysis(
        fd_client,
        tickers=tickers,
        period=args.period,
        limit=args.limit,
        generate_charts=not args.no_charts,
    )


def cmd_full(args, client: CodexClient):
    """Run all analyses end-to-end."""
    networks = parse_networks(args.network)
    no_charts = args.no_charts

    print("=" * 60)
    print("  BULL BEAR LISTINGS — Full Meme Coin Analysis")
    print("=" * 60)

    # 1. Scan
    print("\n[1/6] Token Discovery")
    print("-" * 40)
    scan_df = run_scan(client, networks=networks, limit=args.limit, generate_charts=not no_charts)

    if scan_df.empty:
        print("\nNo tokens found. Aborting.")
        return

    # 2. Lifecycle
    print("\n[2/6] Lifecycle Analysis")
    print("-" * 40)
    run_lifecycle_analysis(
        client, scan_df, limit=min(args.limit, 30), generate_charts=not no_charts
    )

    # 3. Whale detection
    print("\n[3/6] Whale Detection")
    print("-" * 40)
    run_whale_detection(
        client, scan_df, limit=min(args.limit, 20), generate_charts=not no_charts
    )

    # 4. Network comparison
    print("\n[4/6] Network Comparison")
    print("-" * 40)
    run_network_comparison(client, limit=args.limit, generate_charts=not no_charts)

    # 5. Volume/Liquidity anomalies
    print("\n[5/6] Volume/Liquidity Anomalies")
    print("-" * 40)
    run_volume_liquidity_analysis(client, scan_df, generate_charts=not no_charts)

    # 6. Smart money
    print("\n[6/6] Smart Money Tracking")
    print("-" * 40)
    run_smart_money_analysis(client, limit=args.limit, generate_charts=not no_charts)

    print("\n" + "=" * 60)
    print(f"  Analysis complete. Results saved to {OUTPUT_DIR}/")
    print("=" * 60)


def main():
    parser = argparse.ArgumentParser(
        description="Bull Bear Listings — Meme Coin Market Analysis",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )

    subparsers = parser.add_subparsers(dest="command", help="Analysis command to run")

    # Common arguments
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument(
        "--network",
        choices=["solana", "ethereum", "both"],
        default="both",
        help="Network to analyze (default: both)",
    )
    common.add_argument(
        "--limit",
        type=int,
        default=50,
        help="Max tokens to analyze (default: 50)",
    )
    common.add_argument(
        "--no-charts",
        action="store_true",
        help="Skip chart generation",
    )

    subparsers.add_parser("scan", parents=[common], help="Discover trending meme coins")
    subparsers.add_parser("lifecycle", parents=[common], help="Classify token lifecycle phases")
    subparsers.add_parser("whales", parents=[common], help="Detect whale/insider manipulation")
    subparsers.add_parser("compare", parents=[common], help="Compare Solana vs Ethereum ecosystems")
    subparsers.add_parser("anomalies", parents=[common], help="Find volume/liquidity anomalies")
    subparsers.add_parser("smart-money", parents=[common], help="Track profitable wallets")

    pe_ps_parser = subparsers.add_parser("pe-ps", parents=[common], help="Historic PE & PS ratio dashboard")
    pe_ps_parser.add_argument(
        "--tickers",
        type=str,
        default="AAPL,MSFT,GOOGL,AMZN,META",
        help="Comma-separated ticker symbols (default: AAPL,MSFT,GOOGL,AMZN,META)",
    )
    pe_ps_parser.add_argument(
        "--period",
        choices=["annual", "quarterly", "ttm"],
        default="quarterly",
        help="Reporting period (default: quarterly)",
    )

    subparsers.add_parser("full", parents=[common], help="Run all analyses end-to-end")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    try:
        client = CodexClient()
    except ValueError as e:
        print(f"Error: {e}")
        print("Create a .env file with: CODEX_API_KEY=your_key_here")
        sys.exit(1)

    commands = {
        "scan": cmd_scan,
        "lifecycle": cmd_lifecycle,
        "whales": cmd_whales,
        "compare": cmd_compare,
        "anomalies": cmd_anomalies,
        "smart-money": cmd_smart_money,
        "pe-ps": cmd_pe_ps,
        "full": cmd_full,
    }

    handler = commands.get(args.command)
    if handler:
        handler(args, client)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
