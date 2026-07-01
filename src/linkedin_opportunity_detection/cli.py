from __future__ import annotations

import argparse

from linkedin_opportunity_detection.config import get_settings
from linkedin_opportunity_detection.pipeline import OpportunityDetectionPipeline


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Detect agency/marketing/branding opportunities from LinkedIn-style posts."
    )

    parser.add_argument(
        "--input",
        type=str,
        default=None,
        help="Optional CSV input path. If omitted, simulation mode is used.",
    )

    parser.add_argument(
        "--output",
        type=str,
        default=None,
        help="Output folder. Defaults to OUTPUT_DIR from .env or outputs/.",
    )

    parser.add_argument(
        "--notify",
        action="store_true",
        help="Send Slack/Email notifications for high-priority opportunities.",
    )

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    settings = get_settings()
    pipeline = OpportunityDetectionPipeline(settings)

    opportunities = pipeline.run(
        input_path=args.input,
        output_dir=args.output,
        notify=args.notify,
    )

    print("\nTop Opportunities")
    print("-" * 80)

    for opportunity in opportunities[:10]:
        post = opportunity.post
        print(
            f"{opportunity.priority.value:15} | "
            f"Score: {opportunity.score:3} | "
            f"{post.company_name:20} | "
            f"{post.author_name:15} | "
            f"{', '.join(opportunity.matched_keywords) or 'No match'}"
        )

    print("\nDone. Check outputs/sample_output.csv and outputs/sample_output.json")


if __name__ == "__main__":
    main()
