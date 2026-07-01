class OpportunityDetectionError(Exception):
    """Base exception for the opportunity detection project."""


class DataLoadError(OpportunityDetectionError):
    """Raised when input data cannot be loaded."""


class ExportError(OpportunityDetectionError):
    """Raised when output export fails."""
