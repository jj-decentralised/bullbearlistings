"""Historic PE & PS Ratio Dashboard.

Fetches and analyzes Price-to-Earnings and Price-to-Sales ratios
for given tickers using the Financial Datasets API.
"""

import pandas as pd
from tabulate import tabulate

from financialdatasets_client import FinancialDatasetsClient
from config import OUTPUT_DIR
from charts.plots import plot_pe_ps_history, plot_pe_ps_comparison


DEFAULT_TICKERS = ["AAPL", "MSFT", "GOOGL", "AMZN", "META"]


def _fetch_metrics(
    client: FinancialDatasetsClient,
    ticker: str,
    period: str = "quarterly",
    limit: int = 40,
) -> pd.DataFrame:
    """Fetch financial metrics for a single ticker and return as DataFrame."""
    print(f"  Fetching {period} metrics for {ticker}...")
    records = client.get_financial_metrics(ticker, period=period, limit=limit)

    if not records:
        print(f"  No data returned for {ticker}")
        return pd.DataFrame()

    rows = []
    for rec in records:
        rows.append({
            "ticker": ticker,
            "report_period": rec.get("report_period"),
            "period": rec.get("period"),
            "pe_ratio": rec.get("pe_ratio"),
            "ps_ratio": rec.get("ps_ratio"),
            "pb_ratio": rec.get("pb_ratio"),
            "peg_ratio": rec.get("peg_ratio"),
            "ev_ebitda_ratio": rec.get("ev_ebitda_ratio"),
            "ev_revenue_ratio": rec.get("ev_revenue_ratio"),
            "earnings_per_share": rec.get("earnings_per_share"),
            "revenue_per_share": rec.get("revenue_per_share"),
            "book_value_per_share": rec.get("book_value_per_share"),
            "market_cap": rec.get("market_cap"),
            "enterprise_value": rec.get("enterprise_value"),
        })

    df = pd.DataFrame(rows)
    df["report_period"] = pd.to_datetime(df["report_period"], errors="coerce")
    return df.sort_values("report_period").reset_index(drop=True)


def _summarize(df: pd.DataFrame) -> pd.DataFrame:
    """Create summary statistics for PE/PS ratios by ticker."""
    summary_rows = []
    for ticker, group in df.groupby("ticker"):
        pe = pd.to_numeric(group["pe_ratio"], errors="coerce").dropna()
        ps = pd.to_numeric(group["ps_ratio"], errors="coerce").dropna()
        summary_rows.append({
            "Ticker": ticker,
            "PE Current": pe.iloc[-1] if len(pe) > 0 else None,
            "PE Mean": pe.mean() if len(pe) > 0 else None,
            "PE Median": pe.median() if len(pe) > 0 else None,
            "PE Min": pe.min() if len(pe) > 0 else None,
            "PE Max": pe.max() if len(pe) > 0 else None,
            "PS Current": ps.iloc[-1] if len(ps) > 0 else None,
            "PS Mean": ps.mean() if len(ps) > 0 else None,
            "PS Median": ps.median() if len(ps) > 0 else None,
            "PS Min": ps.min() if len(ps) > 0 else None,
            "PS Max": ps.max() if len(ps) > 0 else None,
            "Periods": len(group),
        })
    return pd.DataFrame(summary_rows)


def run_pe_ps_analysis(
    client: FinancialDatasetsClient,
    tickers: list[str] | None = None,
    period: str = "quarterly",
    limit: int = 40,
    generate_charts: bool = True,
) -> pd.DataFrame:
    """Run PE/PS ratio analysis for a list of tickers.

    Fetches historical financial metrics, generates summary statistics,
    saves CSV output and optional charts.

    Args:
        client: FinancialDatasetsClient instance.
        tickers: List of stock ticker symbols.
        period: 'annual', 'quarterly', or 'ttm'.
        limit: Number of periods per ticker.
        generate_charts: Whether to generate chart PNGs.

    Returns:
        Combined DataFrame of all ticker metrics.
    """
    tickers = tickers or DEFAULT_TICKERS

    print("\n" + "=" * 60)
    print("  PE / PS Ratio Historical Dashboard")
    print("=" * 60)
    print(f"\nTickers: {', '.join(tickers)}")
    print(f"Period: {period} | Limit: {limit} periods per ticker")

    all_frames = []
    for ticker in tickers:
        df = _fetch_metrics(client, ticker, period=period, limit=limit)
        if not df.empty:
            all_frames.append(df)

    if not all_frames:
        print("\n[PE/PS] No data retrieved for any ticker.")
        return pd.DataFrame()

    combined = pd.concat(all_frames, ignore_index=True)

    # Save raw data
    csv_path = OUTPUT_DIR / "pe_ps_ratios.csv"
    combined.to_csv(csv_path, index=False)
    print(f"\n[PE/PS] Saved {len(combined)} records to {csv_path}")

    # Summary table
    summary = _summarize(combined)
    display_cols = [
        "Ticker", "PE Current", "PE Mean", "PE Median",
        "PS Current", "PS Mean", "PS Median", "Periods",
    ]
    available = [c for c in display_cols if c in summary.columns]
    print("\n--- PE / PS Ratio Summary ---")
    print(tabulate(
        summary[available].round(2),
        headers="keys",
        tablefmt="simple",
        showindex=False,
        floatfmt=".2f",
    ))

    summary_csv = OUTPUT_DIR / "pe_ps_summary.csv"
    summary.to_csv(summary_csv, index=False)
    print(f"[PE/PS] Summary saved to {summary_csv}")

    if generate_charts:
        print("\n[PE/PS] Generating charts...")
        for ticker in tickers:
            ticker_df = combined[combined["ticker"] == ticker]
            if not ticker_df.empty:
                plot_pe_ps_history(ticker_df, ticker)
        if len(tickers) > 1:
            plot_pe_ps_comparison(combined, tickers)

    return combined
