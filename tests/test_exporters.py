from datetime import datetime, timezone
from pathlib import Path

from linkedin_opportunity_detection.exporters import export_opportunities
from linkedin_opportunity_detection.models import LeadOpportunity, LeadPriority, LinkedInPost


def test_export_opportunities(tmp_path: Path):
    post = LinkedInPost(
        post_id="1",
        author_name="Aarav",
        author_title="Founder",
        company_name="FinGrowth",
        text="Looking for agency support.",
        likes=10,
        comments=2,
        shares=1,
        posted_at=datetime.now(timezone.utc),
    )

    opportunity = LeadOpportunity(
        post=post,
        matched_keywords=["looking for agency"],
        negative_keywords=[],
        score=80,
        priority=LeadPriority.HIGH_PRIORITY,
        qualified=True,
        reason="Strong intent",
        created_at=datetime.now(timezone.utc),
    )

    csv_path, json_path = export_opportunities([opportunity], tmp_path)

    assert csv_path.exists()
    assert json_path.exists()
    assert csv_path.read_text(encoding="utf-8")
    assert json_path.read_text(encoding="utf-8")
