"""Bull Bear Listings — PE / PS Ratio Dashboard (Streamlit Web App)."""

import os
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from dotenv import load_dotenv

load_dotenv()

from financialdatasets_client import FinancialDatasetsClient

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="PE / PS Ratio Dashboard",
    page_icon="📊",
    layout="wide",
)

COLORS = {
    "cyan": "#00cccc",
    "orange": "#ff8844",
    "green": "#00ff88",
    "purple": "#cc44ff",
    "red": "#ff4444",
    "blue": "#4488ff",
    "yellow": "#ffcc00",
    "white": "#eeeeee",
}
COLOR_LIST = list(COLORS.values())

DEFAULT_TICKERS = "AAPL, MSFT, GOOGL, AMZN, META"


# ---------------------------------------------------------------------------
# Data fetching (cached)
# ---------------------------------------------------------------------------
@st.cache_data(ttl=3600, show_spinner=False)
def fetch_metrics(api_key: str, ticker: str, period: str, limit: int) -> pd.DataFrame:
    """Fetch financial metrics for a single ticker."""
    client = FinancialDatasetsClient(api_key=api_key)
    records = client.get_financial_metrics(ticker, period=period, limit=limit)

    if not records:
        return pd.DataFrame()

    rows = []
    for rec in records:
        rows.append({
            "ticker": ticker,
            "report_period": rec.get("report_period"),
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
    return df.dropna(subset=["report_period"]).sort_values("report_period").reset_index(drop=True)


def load_all_tickers(api_key: str, tickers: list[str], period: str, limit: int) -> pd.DataFrame:
    """Load metrics for all tickers with a progress bar."""
    frames = []
    progress = st.progress(0, text="Fetching data...")
    for i, ticker in enumerate(tickers):
        progress.progress((i) / len(tickers), text=f"Fetching {ticker}...")
        df = fetch_metrics(api_key, ticker, period, limit)
        if not df.empty:
            frames.append(df)
    progress.progress(1.0, text="Done!")
    progress.empty()

    if not frames:
        return pd.DataFrame()
    return pd.concat(frames, ignore_index=True)


# ---------------------------------------------------------------------------
# Summary stats
# ---------------------------------------------------------------------------
def build_summary(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for ticker, group in df.groupby("ticker"):
        pe = pd.to_numeric(group["pe_ratio"], errors="coerce").dropna()
        ps = pd.to_numeric(group["ps_ratio"], errors="coerce").dropna()
        rows.append({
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
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------
# Charts (Plotly for interactivity)
# ---------------------------------------------------------------------------
def chart_single_ticker(df: pd.DataFrame, ticker: str) -> go.Figure:
    """Dual-axis PE/PS line chart for one ticker."""
    tdf = df[df["ticker"] == ticker].copy()
    tdf = tdf.sort_values("report_period")

    fig = make_subplots(specs=[[{"secondary_y": True}]])

    pe = pd.to_numeric(tdf["pe_ratio"], errors="coerce")
    ps = pd.to_numeric(tdf["ps_ratio"], errors="coerce")

    fig.add_trace(
        go.Scatter(
            x=tdf["report_period"], y=pe, name="PE Ratio",
            line=dict(color=COLORS["cyan"], width=2),
            mode="lines+markers", marker=dict(size=5),
        ),
        secondary_y=False,
    )

    # PE median
    if pe.dropna().any():
        median_pe = pe.median()
        fig.add_hline(
            y=median_pe, line_dash="dash", line_color=COLORS["cyan"],
            opacity=0.4, annotation_text=f"PE Median: {median_pe:.1f}",
            annotation_position="top left", secondary_y=False,
        )

    fig.add_trace(
        go.Scatter(
            x=tdf["report_period"], y=ps, name="PS Ratio",
            line=dict(color=COLORS["orange"], width=2),
            mode="lines+markers", marker=dict(size=5, symbol="square"),
        ),
        secondary_y=True,
    )

    if ps.dropna().any():
        median_ps = ps.median()
        fig.add_hline(
            y=median_ps, line_dash="dash", line_color=COLORS["orange"],
            opacity=0.4, annotation_text=f"PS Median: {median_ps:.1f}",
            annotation_position="top right", secondary_y=True,
        )

    fig.update_layout(
        title=f"{ticker} — Historic PE & PS Ratios",
        template="plotly_dark",
        paper_bgcolor="#1a1a2e",
        plot_bgcolor="#1a1a2e",
        height=450,
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left"),
    )
    fig.update_yaxes(title_text="PE Ratio", secondary_y=False, color=COLORS["cyan"])
    fig.update_yaxes(title_text="PS Ratio", secondary_y=True, color=COLORS["orange"])
    fig.update_xaxes(title_text="Report Period")

    return fig


def chart_comparison(df: pd.DataFrame, tickers: list[str], metric: str) -> go.Figure:
    """Multi-ticker comparison chart for a given metric."""
    nice_name = metric.replace("_", " ").upper().replace("RATIO", "Ratio")
    fig = go.Figure()

    for i, ticker in enumerate(tickers):
        tdf = df[df["ticker"] == ticker].copy()
        if tdf.empty:
            continue
        tdf = tdf.sort_values("report_period")
        vals = pd.to_numeric(tdf[metric], errors="coerce")
        color = COLOR_LIST[i % len(COLOR_LIST)]
        fig.add_trace(go.Scatter(
            x=tdf["report_period"], y=vals, name=ticker,
            line=dict(color=color, width=2),
            mode="lines+markers", marker=dict(size=4),
        ))

    fig.update_layout(
        title=f"{nice_name} — Multi-Ticker Comparison",
        template="plotly_dark",
        paper_bgcolor="#1a1a2e",
        plot_bgcolor="#1a1a2e",
        height=450,
        hovermode="x unified",
        yaxis_title=nice_name,
        xaxis_title="Report Period",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left"),
    )
    return fig


# ---------------------------------------------------------------------------
# Main UI
# ---------------------------------------------------------------------------
def main():
    st.title("PE / PS Ratio Dashboard")
    st.caption("Historic valuation ratios powered by financialdatasets.ai")

    # Sidebar controls
    with st.sidebar:
        st.header("Settings")

        api_key = os.getenv("FINANCIAL_DATASETS_API_KEY", "")
        if not api_key:
            api_key = st.text_input(
                "Financial Datasets API Key",
                type="password",
                help="Get your key at financialdatasets.ai",
            )
        if not api_key:
            st.warning("Enter your API key to get started.")
            st.stop()

        ticker_input = st.text_input(
            "Tickers (comma-separated)",
            value=DEFAULT_TICKERS,
            help="e.g. AAPL, TSLA, NVDA",
        )
        tickers = [t.strip().upper() for t in ticker_input.split(",") if t.strip()]

        period = st.selectbox("Period", ["quarterly", "annual", "ttm"], index=0)
        limit = st.slider("Max periods per ticker", min_value=4, max_value=80, value=40, step=4)

        fetch_btn = st.button("Fetch Data", type="primary", use_container_width=True)

    # Session state for data persistence across reruns
    if fetch_btn and tickers:
        with st.spinner("Loading data..."):
            data = load_all_tickers(api_key, tickers, period, limit)
        st.session_state["pe_ps_data"] = data
        st.session_state["pe_ps_tickers"] = tickers

    data = st.session_state.get("pe_ps_data")
    tickers = st.session_state.get("pe_ps_tickers", [])

    if data is None or data.empty:
        st.info("Configure tickers in the sidebar and click **Fetch Data** to begin.")
        return

    # ---- Summary metrics row ----
    summary = build_summary(data)
    st.subheader("Summary")
    st.dataframe(
        summary.style.format(precision=2, na_rep="—"),
        use_container_width=True,
        hide_index=True,
    )

    # ---- Per-ticker charts ----
    st.subheader("Per-Ticker History")
    tabs = st.tabs(tickers)
    for tab, ticker in zip(tabs, tickers):
        with tab:
            fig = chart_single_ticker(data, ticker)
            st.plotly_chart(fig, use_container_width=True)

    # ---- Comparison charts ----
    if len(tickers) > 1:
        st.subheader("Multi-Ticker Comparison")
        col1, col2 = st.columns(2)
        with col1:
            fig_pe = chart_comparison(data, tickers, "pe_ratio")
            st.plotly_chart(fig_pe, use_container_width=True)
        with col2:
            fig_ps = chart_comparison(data, tickers, "ps_ratio")
            st.plotly_chart(fig_ps, use_container_width=True)

        # Additional ratios
        with st.expander("More Valuation Ratios"):
            extra_col1, extra_col2 = st.columns(2)
            with extra_col1:
                fig_pb = chart_comparison(data, tickers, "pb_ratio")
                st.plotly_chart(fig_pb, use_container_width=True)
            with extra_col2:
                fig_ev = chart_comparison(data, tickers, "ev_ebitda_ratio")
                st.plotly_chart(fig_ev, use_container_width=True)

    # ---- Raw data ----
    with st.expander("Raw Data"):
        st.dataframe(data, use_container_width=True, hide_index=True)
        csv = data.to_csv(index=False)
        st.download_button("Download CSV", csv, "pe_ps_ratios.csv", "text/csv")


if __name__ == "__main__":
    main()
