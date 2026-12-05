"""Clases de operaciones de trading.

Responsable: Anderson.

Aquí se aplican herencia y polimorfismo: Operacion es la clase abstracta y
Forward / NDF sobrescriben calcular_resultado().

Las fórmulas viven en servicios/calculos.py y las validaciones en
servicios/validaciones.py. Este módulo solo modela los datos y el
comportamiento de cada tipo de operación.
"""

from abc import ABC, abstractmethod

from modelos.personas import Contraparte, Trader
from servicios.calculos import (
    calcular_liquidacion_ndf,
    calcular_puntos_forward,
    calcular_resultado_forward,
    calcular_tc_forward,
)
from servicios.validaciones import (
    validar_fecha,
    validar_monto,
    validar_tasa,
    validar_texto,
    validar_tipo_cambio,
)


class Mercado:
    """Datos de mercado necesarios para cotizar una operación.

    Las tasas se reciben en decimal (0.055 = 5.5%).
    """

    def __init__(self, spot: float, tasa_local: float, tasa_extranjera: float) -> None:
        self._spot = spot
        self._tasa_local = tasa_local
        self._tasa_extranjera = tasa_extranjera

    @property
    def spot(self) -> float:
        return self._spot

    @property
    def tasa_local(self) -> float:
        return self._tasa_local

    @property
    def tasa_extranjera(self) -> float:
        return self._tasa_extranjera

    def calcular_puntos_forward(self, dias: int) -> float:
        """Puntos forward para el plazo indicado."""
        if dias <= 0:
            raise ValueError("Los días al vencimiento deben ser mayores a cero.")
        return calcular_puntos_forward(
            self._spot,
            self._tasa_local,
            self._tasa_extranjera,
            dias,
        )

    def calcular_tc_forward(self, dias: int) -> float:
        """Tipo de cambio forward = spot + puntos forward."""
        puntos = self.calcular_puntos_forward(dias)
        return calcular_tc_forward(self._spot, puntos)

    def validar_datos(self) -> bool:
        """Valida el spot y las tasas del mercado."""
        validar_tipo_cambio(self._spot)
        validar_tasa(self._tasa_local)
        validar_tasa(self._tasa_extranjera)
        return True

    def __str__(self) -> str:
        return (
            f"Spot: {self._spot:.4f} | "
            f"Tasa local: {self._tasa_local:.2%} | "
            f"Tasa extranjera: {self._tasa_extranjera:.2%}"
        )


class Operacion(ABC):
    """Clase abstracta con los datos comunes de toda operación."""

    def __init__(
        self,
        id_operacion: str,
        contraparte: Contraparte,
        par_moneda: str,
        monto: float,
        tc_pactado: float,
        fecha_operacion: str,
        fecha_vencimiento: str,
        trader: Trader,
    ) -> None:
        self._id_operacion = id_operacion
        self._contraparte = contraparte
        self._par_moneda = par_moneda
        self._monto = monto
        self._tc_pactado = tc_pactado
        self._fecha_operacion = fecha_operacion
        self._fecha_vencimiento = fecha_vencimiento
        self._trader = trader

    @property
    def id_operacion(self) -> str:
        return self._id_operacion

    @property
    def contraparte(self) -> Contraparte:
        return self._contraparte

    @property
    def par_moneda(self) -> str:
        return self._par_moneda

    @property
    def monto(self) -> float:
        return self._monto

    @property
    def tc_pactado(self) -> float:
        return self._tc_pactado

    @property
    def fecha_operacion(self) -> str:
        return self._fecha_operacion

    @property
    def fecha_vencimiento(self) -> str:
        return self._fecha_vencimiento

    @property
    def trader(self) -> Trader:
        return self._trader

    @property
    def tipo(self) -> str:
        """Nombre del tipo de operación (Forward o NDF)."""
        return type(self).__name__

    @abstractmethod
    def calcular_resultado(self) -> float:
        """Calcula el resultado de la operación según su tipo (polimorfismo)."""
        raise NotImplementedError

    def mostrar_resumen(self) -> str:
        """Devuelve un resumen de la operación para listados y búsquedas."""
        return (
            f"{self.tipo} {self._id_operacion} | "
            f"{self._par_moneda} | "
            f"Contraparte RUC {self._contraparte.ruc} | "
            f"Monto {self._monto:,.2f} | "
            f"TC pactado {self._tc_pactado:.4f} | "
            f"{self._fecha_operacion} -> {self._fecha_vencimiento} | "
            f"Trader {self._trader.nombre}"
        )

    def validar_datos(self) -> bool:
        """Verifica los datos comunes de la operación.

        Lanza DatoInvalidoError si algún dato no cumple las reglas.
        """
        validar_texto(self._id_operacion, "ID de operación")
        validar_texto(self._par_moneda, "par de moneda")
        validar_monto(self._monto)
        validar_tipo_cambio(self._tc_pactado)
        validar_fecha(self._fecha_operacion)
        validar_fecha(self._fecha_vencimiento)
        return True

    def __str__(self) -> str:
        return self.mostrar_resumen()


class Forward(Operacion):
    """Operación Forward con entrega física."""

    def __init__(
        self,
        *args,
        mercado: Mercado | None = None,
        dias: int = 0,
        con_entrega: bool = True,
        **kwargs,
    ) -> None:
        super().__init__(*args, **kwargs)
        self._mercado = mercado
        self._dias = dias
        self._con_entrega = con_entrega

    @property
    def mercado(self) -> Mercado | None:
        return self._mercado

    @property
    def dias(self) -> int:
        return self._dias

    @property
    def con_entrega(self) -> bool:
        return self._con_entrega

    def calcular_puntos_forward(self) -> float:
        """Puntos forward calculados a partir de los datos de mercado."""
        if self._mercado is None:
            raise ValueError("El Forward necesita datos de mercado para calcular los puntos.")
        return self._mercado.calcular_puntos_forward(self._dias)

    def calcular_tc_forward(self) -> float:
        """Tipo de cambio forward = spot + puntos forward."""
        if self._mercado is None:
            raise ValueError("El Forward necesita datos de mercado para calcular el TC forward.")
        return self._mercado.calcular_tc_forward(self._dias)

    def calcular_resultado(self) -> float:
        """Resultado Forward = monto × (tc_forward − tc_pactado)."""
        return calcular_resultado_forward(
            self.monto,
            self.calcular_tc_forward(),
            self.tc_pactado,
        )

    def validar_datos(self) -> bool:
        """Valida los datos comunes y los necesarios para calcular el Forward."""
        super().validar_datos()
        if self._mercado is None:
            raise ValueError("El Forward necesita datos de mercado.")
        if self._dias <= 0:
            raise ValueError("Los días al vencimiento deben ser mayores a cero.")
        self._mercado.validar_datos()
        return True

    def mostrar_resumen(self) -> str:
        entrega = "con entrega" if self._con_entrega else "sin entrega"
        return f"{super().mostrar_resumen()} | {entrega} | {self._dias} días"


class NDF(Operacion):
    """Operación NDF: se liquida por diferencias, sin entrega de moneda."""

    def __init__(
        self,
        *args,
        fecha_fixing: str = "",
        tc_fixing: float = 0.0,
        **kwargs,
    ) -> None:
        super().__init__(*args, **kwargs)
        self._fecha_fixing = fecha_fixing
        self._tc_fixing = tc_fixing

    @property
    def fecha_fixing(self) -> str:
        return self._fecha_fixing

    @property
    def tc_fixing(self) -> float:
        return self._tc_fixing

    def calcular_resultado(self) -> float:
        """Liquidación NDF = monto × (tc_fixing − tc_pactado)."""
        return self.calcular_liquidacion()

    def calcular_liquidacion(self) -> float:
        """Misma liquidación, expuesta con un nombre explícito."""
        if self._tc_fixing <= 0:
            raise ValueError("El NDF necesita un tipo de cambio fixing mayor a cero.")
        return calcular_liquidacion_ndf(
            self.monto,
            self._tc_fixing,
            self.tc_pactado,
        )

    def validar_datos(self) -> bool:
        """Valida los datos comunes y los necesarios para liquidar el NDF."""
        super().validar_datos()
        validar_fecha(self._fecha_fixing)
        validar_tipo_cambio(self._tc_fixing)
        return True

    def mostrar_resumen(self) -> str:
        return (
            f"{super().mostrar_resumen()} | "
            f"Fixing {self._fecha_fixing}: {self._tc_fixing:.4f}"
        )
