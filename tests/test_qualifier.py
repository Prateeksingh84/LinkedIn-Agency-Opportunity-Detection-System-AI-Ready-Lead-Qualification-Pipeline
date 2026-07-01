from datetime import datetime, timezone

from linkedin_opportunity_detection.models import LeadPriority, LinkedInPost
from linkedin_opportunity_detection.qualifier import LeadQualifier


def test_high_priority_agency_intent_post():
    post = LinkedInPost(
        post_id="1",
        author_name="Neha",
        author_title="CMO",
        company_name="HealthNova",
        text="RFP open. We need branding help and a marketing partner for launch.",
        likes=300,
        comments=55,
        shares=20,
        employee_count=200,
        revenue_million_usd=12,
        posted_at=datetime.now(timezone.utc),
    )

    result = LeadQualifier().qualify(post)

    assert result.qualified is True
    assert result.priority == LeadPriority.HIGH_PRIORITY
    assert result.score >= 70
    assert "rfp" in result.matched_keywords


def test_unqualified_job_post():
    post = LinkedInPost(
        post_id="2",
        author_name="Rohan",
        author_title="Software Engineer",
        company_name="CodeCraft",
        text="We are hiring backend engineers. Apply now.",
        likes=500,
        comments=100,
        shares=40,
        employee_count=300,
        revenue_million_usd=20,
        posted_at=datetime.now(timezone.utc),
    )

    result = LeadQualifier().qualify(post)

    assert result.qualified is False
    assert result.priority == LeadPriority.UNQUALIFIED


def test_negative_agency_self_promotion():
    post = LinkedInPost(
        post_id="3",
        author_name="Dev",
        author_title="Agency Owner",
        company_name="GrowthMakers",
        text="We are a marketing agency helping brands scale with paid ads.",
        likes=200,
        comments=40,
        shares=10,
        employee_count=30,
        revenue_million_usd=2,
        posted_at=datetime.now(timezone.utc),
    )

    result = LeadQualifier().qualify(post)

    assert result.qualified is False
    assert "we are a marketing agency" in result.negative_keywords
