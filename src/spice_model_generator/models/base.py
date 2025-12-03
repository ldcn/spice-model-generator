"""Base class for all IC models."""

from abc import ABC, abstractmethod
from typing import Dict, Any


class BaseICModel(ABC):
    """Abstract base class for IC models."""

    def __init__(self, name: str, **kwargs: Any) -> None:
        """
        Initialize the base IC model.

        Args:
            name: Model name/identifier
            **kwargs: Additional model parameters
        """
        self. name = name
        self.parameters: Dict[str, Any] = kwargs

    @abstractmethod
    def to_spice(self) -> str:
        """
        Generate SPICE subcircuit representation.

        Returns:
            SPICE subcircuit code as string
        """
        pass

    @abstractmethod
    def validate(self) -> bool:
        """
        Validate model parameters.

        Returns:
            True if parameters are valid

        Raises:
            ValueError: If parameters are invalid
        """
        pass

    def save(self, filename: str) -> None:
        """
        Save model to file.

        Args:
            filename: Output file path
        """
        with open(filename, "w") as f:
            f.write(self.to_spice())

    def __repr__(self) -> str:
        """String representation of the model."""
        return f"{self.__class__.__name__}(name='{self.name}')"