"""Tests for validation utilities."""

import pytest
from spice_model_generator.utils. validators import validate_positive, validate_range


def test_validate_positive_valid():
    """Test validate_positive with valid values."""
    validate_positive(1.0, "test_param")
    validate_positive(0.001, "test_param")
    validate_positive(1e6, "test_param")
    # Should not raise


def test_validate_positive_invalid():
    """Test validate_positive with invalid values."""
    with pytest.raises(ValueError, match="must be positive"):
        validate_positive(0, "test_param")
    
    with pytest.raises(ValueError, match="must be positive"):
        validate_positive(-1. 0, "test_param")


def test_validate_range_valid():
    """Test validate_range with valid values."""
    validate_range(5.0, "test_param", 0, 10)
    validate_range(0, "test_param", 0, 10)
    validate_range(10, "test_param", 0, 10)
    # Should not raise


def test_validate_range_invalid():
    """Test validate_range with invalid values."""
    with pytest.raises(ValueError, match="must be between"):
        validate_range(-1, "test_param", 0, 10)
    
    with pytest.raises(ValueError, match="must be between"):
        validate_range(11, "test_param", 0, 10)