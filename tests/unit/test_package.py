"""Smoke tests for the installed package."""

from importlib.metadata import version

import prometheus_pi


def test_package_version_matches_distribution():
    """The import and installed distribution expose the same version."""
    assert prometheus_pi.__version__ == version("prometheus-pi")
