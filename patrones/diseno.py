"""Patrones de diseno del sistema.

Responsable: Rene.

- Factory Method: FabricaOperaciones crea Forward o NDF segun el tipo.
- Strategy: EstrategiaCalculo permite cambiar la forma de calcular.
"""

from abc import ABC, abstractmethod

from modelos.operaciones import Forward, NDF, Operacion


class FabricaOperaciones:
    """Crea el objeto Operacion correcto segun el tipo solicitado."""

    def __init__(self) -> None:
        self._contadores = {"FWD": 0, "NDF": 0}

    def crear_operacion(self, tipo: str, **datos) -> Operacion:
        """Devuelve una instancia de Forward o NDF.

        tipo: "forward" o "ndf".
        Si no se envia id_operacion, la fabrica genera uno.
        """
        tipo_normalizado = tipo.strip().lower()
        if tipo_normalizado == "forward":
            prefijo = "FWD"
            clase = Forward
        elif tipo_normalizado == "ndf":
            prefijo = "NDF"
            clase = NDF
        else:
            raise ValueError("El tipo de operacion debe ser 'forward' o 'ndf'.")

        if not datos.get("id_operacion"):
            datos["id_operacion"] = self.siguiente_id(prefijo)
        return clase(**datos)

    def siguiente_id(self, prefijo: str) -> str:
        """Genera un identificador como FWD-001 o NDF-001."""
        prefijo = prefijo.upper()
        if prefijo not in self._contadores:
            self._contadores[prefijo] = 0
        self._contadores[prefijo] += 1
        return f"{prefijo}-{self._contadores[prefijo]:03d}"

    def _siguiente_id(self, prefijo: str) -> str:
        """Alias interno de siguiente_id para mantener compatibilidad."""
        return self.siguiente_id(prefijo)


class EstrategiaCalculo(ABC):
    """Interfaz comun para las estrategias de calculo."""

    @abstractmethod
    def calcular(self, operacion: Operacion) -> float:
        raise NotImplementedError


class CalculoForward(EstrategiaCalculo):
    """Calcula el resultado de una operacion Forward."""

    def calcular(self, operacion: Operacion) -> float:
        if not isinstance(operacion, Forward):
            raise TypeError("La estrategia Forward solo acepta operaciones Forward.")
        return operacion.calcular_resultado()


class CalculoNDF(EstrategiaCalculo):
    """Calcula la liquidacion de una operacion NDF."""

    def calcular(self, operacion: Operacion) -> float:
        if not isinstance(operacion, NDF):
            raise TypeError("La estrategia NDF solo acepta operaciones NDF.")
        return operacion.calcular_resultado()
