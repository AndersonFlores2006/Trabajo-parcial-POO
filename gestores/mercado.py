"""Gestión de los datos de mercado.

Mantiene el objeto Mercado vigente que usan las operaciones Forward
(HU-03, pantallas 5.3.9 y 5.3.10).
"""

from datetime import datetime

from modelos.operaciones import Mercado

PAR_MONEDA = "USD/PEN"
DIAS_REFERENCIA = 90


class GestorMercado:
    """Guarda el spot y las tasas vigentes del simulador."""

    def __init__(
        self,
        spot: float = 3.7100,
        tasa_local: float = 0.0550,
        tasa_extranjera: float = 0.0425,
    ) -> None:
        self._mercado = Mercado(spot, tasa_local, tasa_extranjera)
        self._mercado.validar_datos()
        self._fecha_actualizacion = datetime.now()

    @property
    def mercado(self) -> Mercado:
        return self._mercado

    @property
    def fecha_actualizacion(self) -> datetime:
        return self._fecha_actualizacion

    def actualizar(self, spot: float, tasa_local: float, tasa_extranjera: float) -> Mercado:
        """Reemplaza los datos de mercado.

        Se crea un objeto nuevo para que las operaciones ya registradas
        conserven los datos con los que fueron calculadas.
        """
        nuevo = Mercado(spot, tasa_local, tasa_extranjera)
        nuevo.validar_datos()
        self._mercado = nuevo
        self._fecha_actualizacion = datetime.now()
        return nuevo

    def mercado_con_spot(self, spot: float) -> Mercado:
        """Copia del mercado vigente con otro spot (para una simulación puntual)."""
        copia = Mercado(spot, self._mercado.tasa_local, self._mercado.tasa_extranjera)
        copia.validar_datos()
        return copia

    def mostrar_datos(self, dias: int = DIAS_REFERENCIA) -> str:
        mercado = self._mercado
        return "\n".join(
            [
                f"  Par de monedas      : {PAR_MONEDA}",
                f"  Spot                : {mercado.spot:.4f}",
                f"  {f'Puntos fwd ({dias} d)':<20}: {mercado.calcular_puntos_forward(dias):.4f}",
                f"  {f'TC forward ({dias} d)':<20}: {mercado.calcular_tc_forward(dias):.4f}",
                f"  Tasa local (PEN)    : {mercado.tasa_local:.2%}",
                f"  Tasa extranj. (USD) : {mercado.tasa_extranjera:.2%}",
                f"  Última actualización: {self._fecha_actualizacion:%d/%m/%Y %H:%M}",
            ]
        )
