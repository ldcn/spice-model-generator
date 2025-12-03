"""IC model classes."""

from spice_model_generator.models. base import BaseICModel
from spice_model_generator.models.opamp import OpAmp
from spice_model_generator.models.comparator import Comparator

__all__ = ["BaseICModel", "OpAmp", "Comparator"]