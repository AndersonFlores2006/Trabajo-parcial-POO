"Patrones de diseno del sistema."

from .estrategias import CalculoForward, CalculoNDF, EstrategiaCalculo
from .fabrica import FabricaOperaciones

__all__ = [
    "FabricaOperaciones",
    "EstrategiaCalculo",
    "CalculoForward",
    "CalculoNDF",
]
