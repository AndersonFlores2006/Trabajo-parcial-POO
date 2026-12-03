"""Patrones de diseño del sistema."""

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
