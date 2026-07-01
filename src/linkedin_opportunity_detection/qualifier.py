from __future__ import annotations

import math
import re
from datetime import datetime, timezone

from linkedin_opportunity_detection.models import (
    LeadOpportunity,
    LeadPriority,
    LinkedInPost,
    now_utc,
)


INTENT_KEYWORDS: dict[str, int] = {
    "looking for agency": 22,
    "need marketing help": 22,
    "need branding help": 22,
    "need a creative partner": 20,
    "creative partner": 16,
    "marketing partner": 16,
    "performance marketing": 15,
    "paid ads": 12,
    "linkedin ads": 12,
    "social media agency": 20,
    "branding agency": 20,
    "digital marketing agency": 20,
    "rfp": 25,
    "request for proposal": 25,
    "brand launch": 12,
    "product launch": 10,
    "growth partner": 14,
    "content marketing": 12,
    "seo agency": 18,
    "lead generation agency": 18,
}

NEGATIVE_KEYWORDS: dict[str, int] = {
    "we are a marketing agency": 30,
    "our agency helps": 25,
    "hiring": 20,
    "apply now": 20,
    "job opening": 20,
    "internship": 15,
    "course": 10,
    "training program": 10,
}

DECISION_MAKER_TITLES: dict[str, int] = {
    "founder": 10,
    "co-founder": 10,
    "ceo": 10,
    "cmo": 10,
    "marketing head": 9,
    "head of marketing": 9,
    "growth head": 8,
    "vp marketing": 8,
    "brand manager": 7,
    "marketing manager": 7,
}


class LeadQualifier:
    def __init__(self, high_priority_threshold: int = 70, qualified_threshold: int = 40):
        self.high_priority_threshold = high_priority_threshold
        self.qualified_threshold = qualified_threshold

    def qualify(self, post: LinkedInPost) -> LeadOpportunity:
        text = normalize_text(post.text)
        author_title = normalize_text(post.author_title)

        matched_keywords = find_keyword_matches(text, INTENT_KEYWORDS)
        negative_keywords = find_keyword_matches(text, NEGATIVE_KEYWORDS)

        intent_score = min(45, sum(INTENT_KEYWORDS[keyword] for keyword in matched_keywords))
        engagement_score = calculate_engagement_score(post.engagement)
        company_score = calculate_company_score(post.employee_count)
        revenue_score = calculate_revenue_score(post.revenue_million_usd)
        authority_score = calculate_authority_score(author_title)
        recency_score = calculate_recency_score(post.posted_at)

        penalty = min(30, sum(NEGATIVE_KEYWORDS[keyword] for keyword in negative_keywords))

        raw_score = (
            intent_score
            + engagement_score
            + company_score
            + revenue_score
            + authority_score
            + recency_score
            - penalty
        )

        score = int(max(0, min(100, round(raw_score))))

        has_buying_intent = len(matched_keywords) > 0
        is_negative = penalty >= 25

        if score >= self.high_priority_threshold and has_buying_intent and not is_negative:
            priority = LeadPriority.HIGH_PRIORITY
            qualified = True
        elif score >= self.qualified_threshold and has_buying_intent and not is_negative:
            priority = LeadPriority.QUALIFIED
            qualified = True
        else:
            priority = LeadPriority.UNQUALIFIED
            qualified = False

        reason = build_reason(
            matched_keywords=matched_keywords,
            negative_keywords=negative_keywords,
            score=score,
            priority=priority,
            engagement=post.engagement,
            author_title=post.author_title,
        )

        return LeadOpportunity(
            post=post,
            matched_keywords=matched_keywords,
            negative_keywords=negative_keywords,
            score=score,
            priority=priority,
            qualified=qualified,
            reason=reason,
            created_at=now_utc(),
        )


def normalize_text(value: str) -> str:
    return re.sub(r"\s+", " ", value.lower().strip())


def find_keyword_matches(text: str, weighted_keywords: dict[str, int]) -> list[str]:
    matches = []

    for keyword in weighted_keywords:
        pattern = r"\b" + re.escape(keyword.lower()) + r"\b"
        if re.search(pattern, text):
            matches.append(keyword)

    return matches


def calculate_engagement_score(engagement: int) -> int:
    if engagement <= 0:
        return 0

    # Log scaling prevents viral posts from dominating the full lead score.
    return int(min(20, round(math.log10(engagement + 1) * 8)))


def calculate_company_score(employee_count: int | None) -> int:
    if employee_count is None:
        return 0
    if employee_count >= 500:
        return 10
    if employee_count >= 100:
        return 8
    if employee_count >= 25:
        return 6
    if employee_count >= 5:
        return 3
    return 1


def calculate_revenue_score(revenue_million_usd: float | None) -> int:
    if revenue_million_usd is None:
        return 0
    if revenue_million_usd >= 20:
        return 8
    if revenue_million_usd >= 5:
        return 6
    if revenue_million_usd >= 1:
        return 4
    return 1


def calculate_authority_score(author_title: str) -> int:
    for title, score in DECISION_MAKER_TITLES.items():
        if title in author_title:
            return score
    return 0


def calculate_recency_score(posted_at: datetime | None) -> int:
    if posted_at is None:
        return 0

    if posted_at.tzinfo is None:
        posted_at = posted_at.replace(tzinfo=timezone.utc)

    age_days = max(0, (datetime.now(timezone.utc) - posted_at).days)

    if age_days <= 2:
        return 7
    if age_days <= 7:
        return 5
    if age_days <= 30:
        return 3
    return 0


def build_reason(
    matched_keywords: list[str],
    negative_keywords: list[str],
    score: int,
    priority: LeadPriority,
    engagement: int,
    author_title: str,
) -> str:
    if not matched_keywords:
        return "No strong agency/marketing buying-intent keyword was detected."

    reason = (
        f"Detected buying intent via {matched_keywords}. "
        f"Score={score}, priority={priority.value}, engagement={engagement}."
    )

    if author_title:
        reason += f" Author title signal: {author_title}."

    if negative_keywords:
        reason += f" Negative signals detected: {negative_keywords}."

    return reason
