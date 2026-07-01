from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from enum import Enum
from typing import Any


class LeadPriority(str, Enum):
    HIGH_PRIORITY = "HIGH_PRIORITY"
    QUALIFIED = "QUALIFIED"
    UNQUALIFIED = "UNQUALIFIED"


@dataclass
class LinkedInPost:
    post_id: str
    author_name: str
    author_title: str
    company_name: str
    text: str
    likes: int = 0
    comments: int = 0
    shares: int = 0
    employee_count: int | None = None
    revenue_million_usd: float | None = None
    posted_at: datetime | None = None
    post_url: str | None = None

    @property
    def engagement(self) -> int:
        return max(0, self.likes) + max(0, self.comments) + max(0, self.shares)

    @classmethod
    def from_dict(cls, row: dict[str, Any]) -> "LinkedInPost":
        posted_at = row.get("posted_at")

        if posted_at and not isinstance(posted_at, datetime):
            posted_at = datetime.fromisoformat(str(posted_at).replace("Z", "+00:00"))

        return cls(
            post_id=str(row.get("post_id", "")).strip(),
            author_name=str(row.get("author_name", "")).strip(),
            author_title=str(row.get("author_title", "")).strip(),
            company_name=str(row.get("company_name", "")).strip(),
            text=str(row.get("text", "")).strip(),
            likes=int(float(row.get("likes", 0) or 0)),
            comments=int(float(row.get("comments", 0) or 0)),
            shares=int(float(row.get("shares", 0) or 0)),
            employee_count=to_optional_int(row.get("employee_count")),
            revenue_million_usd=to_optional_float(row.get("revenue_million_usd")),
            posted_at=posted_at,
            post_url=str(row.get("post_url", "")).strip() or None,
        )


@dataclass
class LeadOpportunity:
    post: LinkedInPost
    matched_keywords: list[str]
    negative_keywords: list[str]
    score: int
    priority: LeadPriority
    qualified: bool
    reason: str
    created_at: datetime

    def to_dict(self) -> dict[str, Any]:
        payload = {
            "post_id": self.post.post_id,
            "author_name": self.post.author_name,
            "author_title": self.post.author_title,
            "company_name": self.post.company_name,
            "text": self.post.text,
            "likes": self.post.likes,
            "comments": self.post.comments,
            "shares": self.post.shares,
            "engagement": self.post.engagement,
            "employee_count": self.post.employee_count,
            "revenue_million_usd": self.post.revenue_million_usd,
            "posted_at": self.post.posted_at.isoformat() if self.post.posted_at else None,
            "post_url": self.post.post_url,
            "matched_keywords": ", ".join(self.matched_keywords),
            "negative_keywords": ", ".join(self.negative_keywords),
            "score": self.score,
            "priority": self.priority.value,
            "qualified": self.qualified,
            "reason": self.reason,
            "created_at": self.created_at.isoformat(),
        }
        return payload


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


def to_optional_int(value: Any) -> int | None:
    if value in (None, "", "nan"):
        return None
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return None


def to_optional_float(value: Any) -> float | None:
    if value in (None, "", "nan"):
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None
