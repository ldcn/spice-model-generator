"""SPICE Model Generator - A library for generating SPICE models for analog ICs."""

__version__ = "0.1. 0"

from spice_model_generator.models. opamp import OpAmp
from spice_model_generator.models.comparator import Comparator

__all__ = ["OpAmp", "Comparator"]