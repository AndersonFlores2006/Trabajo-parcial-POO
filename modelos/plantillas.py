"Plantillas de simulacion reutilizables."

from modelos.personas import Contraparte
from servicios.validaciones import validar_tipo_cambio


class Plantilla:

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

    @tc_pactado.setter
    def tc_pactado(self, tc_pactado: float) -> None:
        self._tc_pactado = validar_tipo_cambio(tc_pactado)

    @property
    def dias_vencimiento(self) -> int:
        return self._dias_vencimiento

    @property
    def tipo_operacion(self) -> str:
        return self._tipo_operacion

    def mostrar_datos(self) -> str:
        cliente = self._contraparte.nombre if self._contraparte else "Sin contraparte"
        return (
            f"{self._codigo} | {self._nombre} | {self._par_moneda} | "
            f"TC {self._tc_pactado:.4f} | {self._dias_vencimiento} dias | "
            f"{self._tipo_operacion} | {cliente}"
        )

    def clonar(self) -> "Plantilla":
        "Copia de la plantilla para ajustarla sin modificar la original (Prototype)."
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