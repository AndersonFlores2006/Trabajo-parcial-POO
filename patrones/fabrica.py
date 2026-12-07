"Patron Factory Method: creacion centralizada de operaciones."

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from modelos.operaciones import Operacion


class FabricaOperaciones:
    """Crea operaciones Forward o NDF y genera sus identificadores.

    El menu pide una operacion por tipo ("forward" o "ndf") y no conoce las
    clases concretas. Agregar un tipo nuevo se hace aqui, sin tocar las pantallas.
    """

    def __init__(self) -> None:
        self._contadores = {"FWD": 0, "NDF": 0}

    def crear_operacion(self, tipo: str, **datos) -> Operacion:
        """Devuelve una instancia de Forward o NDF.

        tipo: "forward" o "ndf".
        Si no se envia id_operacion, la fabrica genera uno (FWD-001, NDF-001...).
        """
        from modelos.operaciones import Forward, NDF

        tipo_normalizado = tipo.strip().lower()
        if tipo_normalizado == "forward":
            prefijo, clase = "FWD", Forward
        elif tipo_normalizado == "ndf":
            prefijo, clase = "NDF", NDF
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

    def revertir_id(self, operacion: Operacion) -> None:
        """Libera el ultimo ID generado si la operacion no llego a guardarse."""
        prefijo, _, numero = operacion.id_operacion.partition("-")
        try:
            valor = int(numero)
        except ValueError:
            return
        if self._contadores.get(prefijo) == valor:
            self._contadores[prefijo] = valor - 1
