import os
import time
import requests
from dotenv import load_dotenv

from config import CODEX_API_URL

load_dotenv()


class CodexClient:
    """GraphQL client for the Codex.io API."""

    def __init__(self, api_key: str | None = None):
        self.api_key = api_key or os.getenv("CODEX_API_KEY")
        if not self.api_key:
            raise ValueError(
                "CODEX_API_KEY not set. Add it to .env or pass it directly."
            )
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Authorization": self.api_key,
                "Content-Type": "application/json",
            }
        )

    def query(self, graphql: str, variables: dict | None = None) -> dict:
        """Execute a GraphQL query with retry logic.

        Returns the 'data' portion of the response.
        Raises on GraphQL errors or HTTP failures.
        """
        payload = {"query": graphql}
        if variables:
            payload["variables"] = variables

        last_error = None
        for attempt in range(4):
            if attempt > 0:
                wait = 2 ** attempt
                print(f"  Retry {attempt}/3 in {wait}s...")
                time.sleep(wait)

            try:
                resp = self.session.post(CODEX_API_URL, json=payload, timeout=30)
            except requests.RequestException as e:
                last_error = e
                continue

            if resp.status_code == 429 or resp.status_code >= 500:
                last_error = RuntimeError(
                    f"HTTP {resp.status_code}: {resp.text[:200]}"
                )
                continue

            resp.raise_for_status()
            body = resp.json()

            if "errors" in body:
                raise RuntimeError(f"GraphQL errors: {body['errors']}")

            return body.get("data", {})

        raise RuntimeError(f"Failed after 4 attempts: {last_error}")

    def paginate(self, build_query_fn, parse_fn, max_pages: int = 10):
        """Generic cursor-based pagination.

        Args:
            build_query_fn: callable(cursor) -> (graphql_str, variables)
            parse_fn: callable(data) -> (items, next_cursor)
            max_pages: safety limit on pages to fetch
        """
        all_items = []
        cursor = None
        for _ in range(max_pages):
            graphql, variables = build_query_fn(cursor)
            data = self.query(graphql, variables)
            items, next_cursor = parse_fn(data)
            all_items.extend(items)
            if not next_cursor:
                break
            cursor = next_cursor
        return all_items
