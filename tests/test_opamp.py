"""Tests for op-amp model generation."""

import pytest
from spice_model_generator.models.opamp import OpAmp


def test_opamp_creation():
    """Test basic op-amp model creation."""
    opamp = OpAmp(name="TEST741")
    assert opamp.name == "TEST741"
    assert opamp.open_loop_gain == 100000


def test_opamp_custom_parameters():
    """Test op-amp with custom parameters."""
    opamp = OpAmp(
        name="CUSTOM",
        open_loop_gain=200000,
        bandwidth=3e6,
        slew_rate=13e6,
    )
    assert opamp.open_loop_gain == 200000
    assert opamp.bandwidth == 3e6
    assert opamp.slew_rate == 13e6


def test_opamp_validation():
    """Test parameter validation."""
    with pytest.raises(ValueError):
        OpAmp(name="INVALID", open_loop_gain=-100)

    with pytest.raises(ValueError):
        OpAmp(name="INVALID", bandwidth=0)


def test_opamp_spice_generation():
    """Test SPICE code generation."""
    opamp = OpAmp(name="LM741")
    spice = opamp.to_spice()
    
    assert ". SUBCKT LM741" in spice
    assert "IN+" in spice
    assert "IN-" in spice
    assert ". ENDS LM741" in spice


def test_opamp_save(tmp_path):
    """Test saving model to file."""
    opamp = OpAmp(name="LM741")
    output_file = tmp_path / "lm741.lib"
    opamp.save(str(output_file))
    
    assert output_file.exists()
    content = output_file.read_text()
    assert ". SUBCKT LM741" in content