"""Placeholder test: the package imports and the test toolchain runs."""

import xref73


def test_package_exposes_version() -> None:
    assert isinstance(xref73.__version__, str)
    assert xref73.__version__
