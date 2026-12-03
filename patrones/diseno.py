"""Patrones de diseño del sistema.

Responsable: René.

- Factory Method: FabricaOperaciones crea Forward o NDF según el tipo.
- Strategy: EstrategiaCalculo permite cambiar la forma de calcular.
"""

from abc import ABC, abstractmethod

from modelos.operaciones import Operacion


class FabricaOperaciones:
    """Crea el objeto Operacion correcto según el tipo solicitado."""

    def __init__(self) -> None:
        self._contador = 0

    def crear_operacion(self, tipo: str, **datos) -> Operacion:
        """Devuelve una instancia de Forward o NDF.

        tipo: "forward" o "ndf".
        """
        # TODO (René): implementar con if/elif y devolver la subclase adecuada.
        raise NotImplementedError

    def _siguiente_id(self, prefijo: str) -> str:
        """Genera un identificador como FWD-001 o NDF-001."""
        # TODO (René): implementar.
        raise NotImplementedError


class EstrategiaCalculo(ABC):
    """Interfaz común para las estrategias de cálculo."""

    @abstractmethod
    def calcular(self, operacion: Operacion) -> float:
        raise NotImplementedError


class CalculoForward(EstrategiaCalculo):
    """Calcula el resultado de una operación Forward."""

    def calcular(self, operacion: Operacion) -> float:
        # TODO (René): validar que sea Forward y delegar en servicios/calculos.py.
        raise NotImplementedError


class CalculoNDF(EstrategiaCalculo):
    """Calcula la liquidación de una operación NDF."""

    def calcular(self, operacion: Operacion) -> float:
        # TODO (René): validar que sea NDF y delegar en servicios/calculos.py.
        raise NotImplementedError
