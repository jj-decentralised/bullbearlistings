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
    python main.py full              # Run all analyses
"""

import argparse
import sys

import pandas as pd

from codex_client import CodexClient
from config import SOLANA, ETHEREUM, NETWORK_NAMES, OUTPUT_DIR
from analysis.landing_page import generate_decentralised_landing_page
from analysis.trending_scanner import run_scan
from analysis.lifecycle import run_lifecycle_analysis
from analysis.whale_detection import run_whale_detection
from analysis.network_compare import run_network_comparison
from analysis.volume_liquidity import run_volume_liquidity_analysis
from analysis.smart_money import run_smart_money_analysis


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


def cmd_landing_page(args):
    """Generate the standalone decentralised.co landing page."""
    output_path = OUTPUT_DIR / args.filename
    generate_decentralised_landing_page(output_path=output_path)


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
    subparsers.add_parser("full", parents=[common], help="Run all analyses end-to-end")
    landing_parser = subparsers.add_parser(
        "landing-page",
        help="Generate a Gutenberg-inspired landing page for decentralised.co",
    )
    landing_parser.add_argument(
        "--filename",
        default="decentralised_co_landing_page.html",
        help="HTML filename to write inside the output directory",
    )

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    client_commands = {
        "scan": cmd_scan,
        "lifecycle": cmd_lifecycle,
        "whales": cmd_whales,
        "compare": cmd_compare,
        "anomalies": cmd_anomalies,
        "smart-money": cmd_smart_money,
        "full": cmd_full,
    }
    standalone_commands = {
        "landing-page": cmd_landing_page,
    }

    standalone_handler = standalone_commands.get(args.command)
    if standalone_handler:
        standalone_handler(args)
        return

    handler = client_commands.get(args.command)
    if not handler:
        parser.print_help()
        return

    try:
        client = CodexClient()
    except ValueError as e:
        print(f"Error: {e}")
        print("Create a .env file with: CODEX_API_KEY=your_key_here")
        sys.exit(1)

    handler(args, client)


if __name__ == "__main__":
    main()
