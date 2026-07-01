from pathlib import Path

from linkedin_opportunity_detection.config import get_settings
from linkedin_opportunity_detection.pipeline import OpportunityDetectionPipeline


def test_pipeline_simulation_exports_files(tmp_path: Path):
    settings = get_settings()
    pipeline = OpportunityDetectionPipeline(settings)

    opportunities = pipeline.run(output_dir=tmp_path)

    assert len(opportunities) > 0
    assert (tmp_path / "sample_output.csv").exists()
    assert (tmp_path / "sample_output.json").exists()
