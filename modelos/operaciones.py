"Clases de operaciones de trading."

from abc import ABC, abstractmethod

from modelos.personas import Contraparte, Trader
from patrones.estrategias import CalculoForward, CalculoNDF, EstrategiaCalculo
from servicios.calculos import calcular_puntos_forward, calcular_tc_forward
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
        if dias <= 0:
            raise ValueError("Los días al vencimiento deben ser mayores a cero.")
        return calcular_puntos_forward(
            self._spot,
            self._tasa_local,
            self._tasa_extranjera,
            dias,
        )

    def calcular_tc_forward(self, dias: int) -> float:
        "Tipo de cambio forward = spot + puntos forward."
        puntos = self.calcular_puntos_forward(dias)
        return calcular_tc_forward(self._spot, puntos)

    def validar_datos(self) -> bool:
        "Valida el spot y las tasas del mercado."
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
        estrategia: EstrategiaCalculo | None = None,
    ) -> None:
        self._id_operacion = id_operacion
        self._contraparte = contraparte
        self._par_moneda = par_moneda
        self._monto = monto
        self._tc_pactado = tc_pactado
        self._fecha_operacion = fecha_operacion
        self._fecha_vencimiento = fecha_vencimiento
        self._trader = trader
        self._estrategia = estrategia if estrategia is not None else self._estrategia_por_defecto()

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
        return type(self).__name__

    @property
    def estrategia(self) -> EstrategiaCalculo:
        return self._estrategia

    def cambiar_estrategia(self, estrategia: EstrategiaCalculo) -> None:
        "Reemplaza la forma de calcular sin modificar la operacion (patron Strategy)."
        if not isinstance(estrategia, EstrategiaCalculo):
            raise TypeError("La estrategia debe ser una EstrategiaCalculo.")
        self._estrategia = estrategia

    @abstractmethod
    def _estrategia_por_defecto(self) -> EstrategiaCalculo:
        "Cada tipo de operacion indica cual es su estrategia de calculo inicial."
        raise NotImplementedError

    @abstractmethod
    def calcular_resultado(self) -> float:
        raise NotImplementedError

    def mostrar_resumen(self) -> str:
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
        if self._mercado is None:
            raise ValueError("El Forward necesita datos de mercado para calcular los puntos.")
        return self._mercado.calcular_puntos_forward(self._dias)

    def calcular_tc_forward(self) -> float:
        if self._mercado is None:
            raise ValueError("El Forward necesita datos de mercado para calcular el TC forward.")
        return self._mercado.calcular_tc_forward(self._dias)

    def _estrategia_por_defecto(self) -> EstrategiaCalculo:
        return CalculoForward()

    def calcular_resultado(self) -> float:
        return self._estrategia.calcular(self)

    def validar_datos(self) -> bool:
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

    def _estrategia_por_defecto(self) -> EstrategiaCalculo:
        return CalculoNDF()

    def calcular_resultado(self) -> float:
        return self._estrategia.calcular(self)

    def calcular_liquidacion(self) -> float:
        return self.calcular_resultado()

    def validar_datos(self) -> bool:
        super().validar_datos()
        validar_fecha(self._fecha_fixing)
        validar_tipo_cambio(self._tc_fixing)
        return True

    def mostrar_resumen(self) -> str:
        return (
            f"{super().mostrar_resumen()} | "
            f"Fixing {self._fecha_fixing}: {self._tc_fixing:.4f}"
        )