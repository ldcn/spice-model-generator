"""Pytest configuration and fixtures."""

import pytest
from spice_model_generator.models. opamp import OpAmp
from spice_model_generator.models.comparator import Comparator


@pytest.fixture
def basic_opamp():
    """Fixture providing a basic op-amp model."""
    return OpAmp(name="TEST_OPAMP")


@pytest.fixture
def custom_opamp():
    """Fixture providing a custom op-amp model."""
    return OpAmp(
        name="CUSTOM",
        open_loop_gain=200000,
        bandwidth=5e6,
        slew_rate=20e6,
    )


@pytest.fixture
def basic_comparator():
    """Fixture providing a basic comparator model."""
    return Comparator(name="TEST_COMP")