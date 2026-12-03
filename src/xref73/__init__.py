"""xref73: typed, scored and explained cross-references for the 73-book Catholic canon."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__: str = version("xref73")
except PackageNotFoundError:  # pragma: no cover - only when running from an uninstalled tree
    __version__ = "0.0.0+unknown"

__all__ = ["__version__"]
