"""Parameter validation utilities."""


def validate_positive(value: float, name: str) -> None:
    """
    Validate that a value is positive.

    Args:
        value: Value to validate
        name: Parameter name for error messages

    Raises:
        ValueError: If value is not positive
    """
    if value <= 0:
        raise ValueError(f"{name} must be positive, got {value}")


def validate_range(value: float, name: str, min_val: float, max_val: float) -> None:
    """
    Validate that a value is within a range.

    Args:
        value: Value to validate
        name: Parameter name
        min_val: Minimum allowed value
        max_val: Maximum allowed value

    Raises:
        ValueError: If value is out of range
    """
    if not min_val <= value <= max_val:
        raise ValueError(
            f"{name} must be between {min_val} and {max_val}, got {value}"
        )