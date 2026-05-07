"""Minimal import smoke: same surface area as the README one-liner."""

from reconai import ReconConfig, ReconMonitor


def test_reconai_adapter_imports() -> None:
    assert ReconMonitor is not None
    assert ReconConfig is not None
