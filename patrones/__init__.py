"""Patrones de diseno del sistema."""

from .diseno import (
    CalculoForward,
    CalculoNDF,
    EstrategiaCalculo,
    FabricaOperaciones,
)

__all__ = [
    "FabricaOperaciones",
    "EstrategiaCalculo",
    "CalculoForward",
    "CalculoNDF",
]
