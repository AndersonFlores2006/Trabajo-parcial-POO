"Gestion de los datos de mercado."

from datetime import datetime

from modelos.operaciones import Mercado
from servicios.validaciones import validar_tasa, validar_tipo_cambio

class GestorMercado:

    def __init__(
        self,
        spot: float = 3.7100,
        tasa_local: float = 0.0550,
        tasa_extranjera: float = 0.0425,
    ) -> None:
        self._mercado = Mercado(spot, tasa_local, tasa_extranjera)
        self._fecha_actualizacion = datetime.now()

    @property
    def mercado(self) -> Mercado:
        return self._mercado

    @property
    def fecha_actualizacion(self) -> str:
        return self._fecha_actualizacion.strftime("%d/%m/%Y %H:%M")

    def actualizar(self, spot: float, tasa_local: float, tasa_extranjera: float) -> None:
        spot_validado = validar_tipo_cambio(spot)
        local_validada = validar_tasa(tasa_local)
        extranjera_validada = validar_tasa(tasa_extranjera)
        self._mercado = Mercado(spot_validado, local_validada, extranjera_validada)
        self._fecha_actualizacion = datetime.now()

    def crear_mercado_con_spot(self, spot: float) -> Mercado:
        spot_validado = validar_tipo_cambio(spot)
        return Mercado(
            spot_validado,
            self._mercado.tasa_local,
            self._mercado.tasa_extranjera,
        )

    def calcular_puntos(self, dias: int) -> float:
        return self._mercado.calcular_puntos_forward(dias)

    def calcular_tc_forward(self, dias: int) -> float:
        return self._mercado.calcular_tc_forward(dias)

    def mostrar_datos(self, dias: int = 90) -> str:
        puntos = self.calcular_puntos(dias)
        tc_forward = self.calcular_tc_forward(dias)
        return (
            "  Par de monedas           : USD/PEN\n"
            f"  Spot                     : {self._mercado.spot:.4f}\n"
            f"  Puntos forward ({dias} dias): {puntos:.4f}\n"
            f"  Tipo de cambio forward   : {tc_forward:.4f}\n"
            f"  Tasa local               : {self._mercado.tasa_local:.2%}\n"
            f"  Tasa extranjera          : {self._mercado.tasa_extranjera:.2%}\n"
            f"  Fecha de actualizacion   : {self.fecha_actualizacion}"
        )
