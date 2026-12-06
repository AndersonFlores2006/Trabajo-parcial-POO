"""Plantillas de simulacion reutilizables.

Responsable: Rene.
"""

from modelos.personas import Contraparte


class Plantilla:
    """Guarda parametros reutilizables para crear nuevas simulaciones."""

    def __init__(
        self,
        nombre: str,
        contraparte: Contraparte | None,
        par_moneda: str,
        tc_pactado: float,
        dias_vencimiento: int,
        tipo_operacion: str,
        codigo: str = "",
    ) -> None:
        self._nombre = nombre
        self._contraparte = contraparte
        self._par_moneda = par_moneda
        self._tc_pactado = tc_pactado
        self._dias_vencimiento = dias_vencimiento
        self._tipo_operacion = tipo_operacion
        self._codigo = codigo

    @property
    def codigo(self) -> str:
        return self._codigo

    @codigo.setter
    def codigo(self, codigo: str) -> None:
        self._codigo = codigo

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def contraparte(self) -> Contraparte | None:
        return self._contraparte

    @property
    def par_moneda(self) -> str:
        return self._par_moneda

    @property
    def tc_pactado(self) -> float:
        return self._tc_pactado

    @property
    def dias_vencimiento(self) -> int:
        return self._dias_vencimiento

    @property
    def tipo_operacion(self) -> str:
        return self._tipo_operacion

    def mostrar_datos(self) -> str:
        """Resumen de los parametros guardados en la plantilla."""
        cliente = self._contraparte.nombre if self._contraparte else "Sin contraparte"
        return (
            f"{self._codigo} | {self._nombre} | {self._par_moneda} | "
            f"TC {self._tc_pactado:.4f} | {self._dias_vencimiento} dias | "
            f"{self._tipo_operacion} | {cliente}"
        )

    def clonar(self) -> "Plantilla":
        """Devuelve una copia de la plantilla (patron Prototype)."""
        return Plantilla(
            self._nombre,
            self._contraparte,
            self._par_moneda,
            self._tc_pactado,
            self._dias_vencimiento,
            self._tipo_operacion,
            self._codigo,
        )

    def __str__(self) -> str:
        return self.mostrar_datos()
