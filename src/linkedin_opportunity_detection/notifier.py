from __future__ import annotations

import smtplib
from email.mime.text import MIMEText

import requests

from linkedin_opportunity_detection.config import Settings
from linkedin_opportunity_detection.logger import get_logger
from linkedin_opportunity_detection.models import LeadOpportunity, LeadPriority

logger = get_logger(__name__)


class NotificationService:
    def __init__(self, settings: Settings):
        self.settings = settings

    def notify_high_priority(self, opportunities: list[LeadOpportunity]) -> None:
        high_priority = [
            opportunity
            for opportunity in opportunities
            if opportunity.priority == LeadPriority.HIGH_PRIORITY
        ]

        if not high_priority:
            logger.info("No high-priority opportunities found for notification")
            return

        message = self._build_message(high_priority)

        self._send_slack(message)
        self._send_email(message)

    def _build_message(self, opportunities: list[LeadOpportunity]) -> str:
        lines = ["🚨 High-priority agency opportunities detected"]

        for opportunity in opportunities:
            post = opportunity.post
            lines.append(
                f"- {post.company_name} | {post.author_name} ({post.author_title}) "
                f"| Score: {opportunity.score} | Keywords: {', '.join(opportunity.matched_keywords)} "
                f"| URL: {post.post_url or 'N/A'}"
            )

        return "\n".join(lines)

    def _send_slack(self, message: str) -> None:
        webhook = self.settings.slack_webhook_url

        if not webhook:
            logger.info("Slack webhook not configured; skipping Slack notification")
            return

        try:
            response = requests.post(webhook, json={"text": message}, timeout=10)
            response.raise_for_status()
            logger.info("Slack notification sent")
        except requests.RequestException as exc:
            logger.error("Slack notification failed: %s", exc)

    def _send_email(self, message: str) -> None:
        if not all(
            [
                self.settings.smtp_host,
                self.settings.smtp_user,
                self.settings.smtp_pass,
                self.settings.notification_email,
            ]
        ):
            logger.info("SMTP settings incomplete; skipping email notification")
            return

        try:
            email = MIMEText(message)
            email["Subject"] = "High-Priority LinkedIn Agency Opportunities"
            email["From"] = self.settings.smtp_user
            email["To"] = self.settings.notification_email

            with smtplib.SMTP(self.settings.smtp_host, self.settings.smtp_port) as server:
                server.starttls()
                server.login(self.settings.smtp_user, self.settings.smtp_pass)
                server.send_message(email)

            logger.info("Email notification sent")

        except Exception as exc:
            logger.error("Email notification failed: %s", exc)
