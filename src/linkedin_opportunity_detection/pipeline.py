from __future__ import annotations

from pathlib import Path

from linkedin_opportunity_detection.config import Settings
from linkedin_opportunity_detection.data_loader import load_posts_from_csv, load_simulated_posts
from linkedin_opportunity_detection.exporters import export_opportunities
from linkedin_opportunity_detection.logger import get_logger
from linkedin_opportunity_detection.models import LeadOpportunity
from linkedin_opportunity_detection.notifier import NotificationService
from linkedin_opportunity_detection.qualifier import LeadQualifier

logger = get_logger(__name__)


class OpportunityDetectionPipeline:
    def __init__(self, settings: Settings):
        self.settings = settings
        self.qualifier = LeadQualifier(
            high_priority_threshold=settings.high_priority_threshold,
            qualified_threshold=settings.qualified_threshold,
        )

    def run(
        self,
        input_path: str | Path | None = None,
        output_dir: str | Path | None = None,
        notify: bool = False,
    ) -> list[LeadOpportunity]:
        posts = load_posts_from_csv(input_path) if input_path else load_simulated_posts()

        opportunities = [self.qualifier.qualify(post) for post in posts]

        opportunities.sort(
            key=lambda opportunity: (
                opportunity.qualified,
                opportunity.score,
                opportunity.post.engagement,
            ),
            reverse=True,
        )

        target_output_dir = output_dir or self.settings.output_dir
        csv_path, json_path = export_opportunities(opportunities, target_output_dir)

        if notify:
            NotificationService(self.settings).notify_high_priority(opportunities)

        logger.info("Pipeline completed")
        logger.info("CSV output: %s", csv_path)
        logger.info("JSON output: %s", json_path)

        return opportunities
