from dataclasses import dataclass
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    linkedin_access_token: str | None
    slack_webhook_url: str | None

    smtp_host: str | None
    smtp_port: int
    smtp_user: str | None
    smtp_pass: str | None
    notification_email: str | None

    high_priority_threshold: int
    qualified_threshold: int
    output_dir: Path


def get_settings() -> Settings:
    """Load runtime settings from environment variables."""
    return Settings(
        linkedin_access_token=os.getenv("LINKEDIN_ACCESS_TOKEN") or None,
        slack_webhook_url=os.getenv("SLACK_WEBHOOK_URL") or None,
        smtp_host=os.getenv("SMTP_HOST") or None,
        smtp_port=int(os.getenv("SMTP_PORT", "587")),
        smtp_user=os.getenv("SMTP_USER") or None,
        smtp_pass=os.getenv("SMTP_PASS") or None,
        notification_email=os.getenv("NOTIFICATION_EMAIL") or None,
        high_priority_threshold=int(os.getenv("HIGH_PRIORITY_THRESHOLD", "70")),
        qualified_threshold=int(os.getenv("QUALIFIED_THRESHOLD", "40")),
        output_dir=Path(os.getenv("OUTPUT_DIR", "outputs")),
    )
