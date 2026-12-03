"""Clases de operaciones de trading.

Responsable: Anderson.

Aquí se aplican herencia y polimorfismo: Operacion es la clase abstracta y
Forward / NDF sobrescriben calcular_resultado().
"""

from abc import ABC, abstractmethod

from modelos.personas import Contraparte, Trader


class Mercado:
    """Datos de mercado necesarios para cotizar una operación."""

    def __init__(self, spot: float, tasa_local: float, tasa_extranjera: float) -> None:
        self._spot = spot
        self._tasa_local = tasa_local
        self._tasa_extranjera = tasa_extranjera

    def calcular_puntos_forward(self, dias: int) -> float:
        """Puntos forward según la fórmula documentada en servicios/calculos.py."""
        # TODO (Anderson): delegar en calcular_puntos_forward.
        raise NotImplementedError

    def calcular_tc_forward(self, dias: int) -> float:
        """Tipo de cambio forward = spot + puntos forward."""
        # TODO (Anderson): implementar.
        raise NotImplementedError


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
    def monto(self) -> float:
        return self._monto

    @property
    def tc_pactado(self) -> float:
        return self._tc_pactado

    @abstractmethod
    def calcular_resultado(self) -> float:
        """Calcula el resultado de la operación según su tipo (polimorfismo)."""
        raise NotImplementedError

    def mostrar_resumen(self) -> str:
        """Devuelve un resumen de la operación para listados y búsquedas."""
        # TODO (Anderson): implementar.
        raise NotImplementedError

    def validar_datos(self) -> bool:
        """Verifica que monto y tipo de cambio sean válidos."""
        # TODO (Anderson): implementar usando servicios/validaciones.py.
        raise NotImplementedError


class Forward(Operacion):
    """Operación Forward con entrega física."""

    def __init__(self, *args, con_entrega: bool = True, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self._con_entrega = con_entrega

    def calcular_puntos_forward(self) -> float:
        """Puntos forward calculados a partir de los datos de mercado."""
        # TODO (Anderson): implementar.
        raise NotImplementedError

    def calcular_resultado(self) -> float:
        """Resultado Forward = monto × (tc_forward − tc_pactado)."""
        # TODO (Anderson): implementar.
        raise NotImplementedError


class NDF(Operacion):
    """Operación NDF: se liquida por diferencias, sin entrega de moneda."""

    def __init__(self, *args, fecha_fixing: str = "", tc_fixing: float = 0.0, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self._fecha_fixing = fecha_fixing
        self._tc_fixing = tc_fixing

    def calcular_resultado(self) -> float:
        """Liquidación NDF = monto × (tc_fixing − tc_pactado)."""
        # TODO (Anderson): implementar.
        raise NotImplementedError

    def calcular_liquidacion(self) -> float:
        """Misma liquidación, expuesta con un nombre explícito."""
        # TODO (Anderson): implementar.
        raise NotImplementedError
