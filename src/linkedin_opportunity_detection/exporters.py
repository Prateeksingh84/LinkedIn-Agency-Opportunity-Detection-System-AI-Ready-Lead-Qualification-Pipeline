from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from linkedin_opportunity_detection.exceptions import ExportError
from linkedin_opportunity_detection.logger import get_logger
from linkedin_opportunity_detection.models import LeadOpportunity

logger = get_logger(__name__)


def export_opportunities(
    opportunities: list[LeadOpportunity],
    output_dir: str | Path,
    csv_name: str = "sample_output.csv",
    json_name: str = "sample_output.json",
) -> tuple[Path, Path]:
    """Export opportunities to CSV and JSON."""
    try:
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        rows = [opportunity.to_dict() for opportunity in opportunities]

        csv_path = output_path / csv_name
        json_path = output_path / json_name

        pd.DataFrame(rows).to_csv(csv_path, index=False)

        with json_path.open("w", encoding="utf-8") as file:
            json.dump(rows, file, indent=2, ensure_ascii=False)

        logger.info("Exported %s opportunities to %s and %s", len(rows), csv_path, json_path)

        return csv_path, json_path

    except Exception as exc:
        raise ExportError(f"Failed to export opportunities: {exc}") from exc
