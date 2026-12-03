"""Plantillas de simulación reutilizables.

Responsable: René.
"""

from modelos.personas import Contraparte


class Plantilla:
    """Guarda parámetros reutilizables para crear nuevas simulaciones."""

    def __init__(
        self,
        nombre: str,
        contraparte: Contraparte,
        par_moneda: str,
        tc_pactado: float,
        dias_vencimiento: int,
        tipo_operacion: str,
    ) -> None:
        self._nombre = nombre
        self._contraparte = contraparte
        self._par_moneda = par_moneda
        self._tc_pactado = tc_pactado
        self._dias_vencimiento = dias_vencimiento
        self._tipo_operacion = tipo_operacion

    @property
    def nombre(self) -> str:
        return self._nombre

    def mostrar_datos(self) -> str:
        """Resumen de los parámetros guardados en la plantilla."""
        # TODO (René): implementar.
        raise NotImplementedError

    def clonar(self) -> "Plantilla":
        """Devuelve una copia de la plantilla (patrón Prototype)."""
        # TODO (René): implementar.
        raise NotImplementedError
