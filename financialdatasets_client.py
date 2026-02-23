"""REST client for the Financial Datasets API (financialdatasets.ai)."""

import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

FINANCIAL_DATASETS_BASE_URL = "https://api.financialdatasets.ai"


class FinancialDatasetsClient:
    """REST client for the Financial Datasets API."""

    def __init__(self, api_key: str | None = None):
        self.api_key = api_key or os.getenv("FINANCIAL_DATASETS_API_KEY")
        if not self.api_key:
            raise ValueError(
                "FINANCIAL_DATASETS_API_KEY not set. Add it to .env or pass it directly."
            )
        self.session = requests.Session()
        self.session.headers.update({"X-API-KEY": self.api_key})

    def get(self, endpoint: str, params: dict | None = None) -> dict:
        """Execute a GET request with retry logic.

        Returns the JSON response body.
        Raises on HTTP failures after retries.
        """
        url = f"{FINANCIAL_DATASETS_BASE_URL}{endpoint}"
        last_error = None

        for attempt in range(4):
            if attempt > 0:
                wait = 2 ** attempt
                print(f"  Retry {attempt}/3 in {wait}s...")
                time.sleep(wait)

            try:
                resp = self.session.get(url, params=params, timeout=30)
            except requests.RequestException as e:
                last_error = e
                continue

            if resp.status_code == 429 or resp.status_code >= 500:
                last_error = RuntimeError(
                    f"HTTP {resp.status_code}: {resp.text[:200]}"
                )
                continue

            resp.raise_for_status()
            return resp.json()

        raise RuntimeError(f"Failed after 4 attempts: {last_error}")

    def get_financial_metrics(
        self,
        ticker: str,
        period: str = "annual",
        limit: int = 30,
        report_period_gte: str | None = None,
        report_period_lte: str | None = None,
    ) -> list[dict]:
        """Fetch financial metrics including PE and PS ratios.

        Args:
            ticker: Stock symbol (e.g. 'AAPL').
            period: 'annual', 'quarterly', or 'ttm'.
            limit: Number of periods to return.
            report_period_gte: Start date filter (YYYY-MM-DD).
            report_period_lte: End date filter (YYYY-MM-DD).

        Returns:
            List of financial metric records.
        """
        params = {"ticker": ticker, "period": period, "limit": limit}
        if report_period_gte:
            params["report_period_gte"] = report_period_gte
        if report_period_lte:
            params["report_period_lte"] = report_period_lte

        data = self.get("/financial-metrics", params=params)
        return data.get("financial_metrics", [])
