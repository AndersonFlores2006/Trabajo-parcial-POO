"Patrones de diseno del sistema."

from abc import ABC, abstractmethod

from modelos.operaciones import Forward, NDF, Operacion


class FabricaOperaciones:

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
        prefijo = prefijo.upper()
        if prefijo not in self._contadores:
            self._contadores[prefijo] = 0
        self._contadores[prefijo] += 1
        return f"{prefijo}-{self._contadores[prefijo]:03d}"

    def _siguiente_id(self, prefijo: str) -> str:
        return self.siguiente_id(prefijo)


class EstrategiaCalculo(ABC):

    @abstractmethod
    def calcular(self, operacion: Operacion) -> float:
        raise NotImplementedError


class CalculoForward(EstrategiaCalculo):

    def calcular(self, operacion: Operacion) -> float:
        if not isinstance(operacion, Forward):
            raise TypeError("La estrategia Forward solo acepta operaciones Forward.")
        return operacion.calcular_resultado()


class CalculoNDF(EstrategiaCalculo):

    def calcular(self, operacion: Operacion) -> float:
        if not isinstance(operacion, NDF):
            raise TypeError("La estrategia NDF solo acepta operaciones NDF.")
        return operacion.calcular_resultado()
