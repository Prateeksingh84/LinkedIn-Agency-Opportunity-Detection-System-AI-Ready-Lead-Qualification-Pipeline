from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from linkedin_opportunity_detection.exceptions import DataLoadError
from linkedin_opportunity_detection.logger import get_logger
from linkedin_opportunity_detection.models import LinkedInPost

logger = get_logger(__name__)


REQUIRED_COLUMNS = {
    "post_id",
    "author_name",
    "author_title",
    "company_name",
    "text",
}


def load_posts_from_csv(path: str | Path) -> list[LinkedInPost]:
    """Load LinkedIn-style posts from a CSV file."""
    file_path = Path(path)

    if not file_path.exists():
        raise DataLoadError(f"Input CSV not found: {file_path}")

    dataframe = pd.read_csv(file_path)
    missing = REQUIRED_COLUMNS - set(dataframe.columns)

    if missing:
        raise DataLoadError(f"CSV missing required columns: {sorted(missing)}")

    posts = [LinkedInPost.from_dict(row) for row in dataframe.to_dict(orient="records")]
    logger.info("Loaded %s posts from %s", len(posts), file_path)

    return posts


def load_simulated_posts() -> list[LinkedInPost]:
    """Fallback simulation mode with realistic sample posts."""
    logger.info("Running in simulation mode")

    rows = [
        {
            "post_id": "sim-live-001",
            "author_name": "Aarav Mehta",
            "author_title": "Founder",
            "company_name": "FinGrowth Labs",
            "text": "We are looking for agency support for performance marketing and LinkedIn ads. Need a partner who can start this month.",
            "likes": 220,
            "comments": 45,
            "shares": 18,
            "employee_count": 85,
            "revenue_million_usd": 7.5,
            "posted_at": datetime(2026, 6, 29, tzinfo=timezone.utc).isoformat(),
            "post_url": "https://linkedin.com/feed/update/sim-live-001",
        },
        {
            "post_id": "sim-live-002",
            "author_name": "Neha Kapoor",
            "author_title": "CMO",
            "company_name": "HealthNova",
            "text": "RFP open: we need branding help for a new healthcare product launch across India.",
            "likes": 410,
            "comments": 63,
            "shares": 22,
            "employee_count": 230,
            "revenue_million_usd": 18.2,
            "posted_at": datetime(2026, 6, 30, tzinfo=timezone.utc).isoformat(),
            "post_url": "https://linkedin.com/feed/update/sim-live-002",
        },
        {
            "post_id": "sim-live-003",
            "author_name": "Rohan Iyer",
            "author_title": "Software Engineer",
            "company_name": "CodeCraft",
            "text": "We are hiring backend engineers for our platform team. Apply now.",
            "likes": 130,
            "comments": 25,
            "shares": 5,
            "employee_count": 120,
            "revenue_million_usd": 9.1,
            "posted_at": datetime(2026, 6, 24, tzinfo=timezone.utc).isoformat(),
            "post_url": "https://linkedin.com/feed/update/sim-live-003",
        },
    ]

    return [LinkedInPost.from_dict(row) for row in rows]


class LinkedInOfficialApiClient:
    """
    API-ready placeholder.

    Use this only with approved LinkedIn API access or compliant exported data.
    This class intentionally does not implement scraping or private-data collection.
    """

    def __init__(self, access_token: str):
        self.access_token = access_token

    def fetch_posts(self) -> list[LinkedInPost]:
        logger.warning(
            "Official LinkedIn API integration is not implemented in this template. "
            "Using CSV or simulation mode is recommended."
        )
        return []
