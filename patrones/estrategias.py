"Patrones de diseno del sistema."

from abc import ABC, abstractmethod

from servicios.calculos import calcular_liquidacion_ndf, calcular_resultado_forward


class EstrategiaCalculo(ABC):
    """Interfaz comun de las estrategias de calculo.

    Cada operacion guarda una estrategia y le delega el calculo de su
    resultado. Asi la formula vive en su propia clase y puede cambiarse sin
    tocar la jerarquia de operaciones.
    """

    @abstractmethod
    def calcular(self, operacion) -> float:
        raise NotImplementedError


class CalculoForward(EstrategiaCalculo):
    "Resultado de un Forward = monto x (tc_forward - tc_pactado)."

    def calcular(self, operacion) -> float:
        from modelos.operaciones import Forward

        if not isinstance(operacion, Forward):
            raise TypeError("La estrategia Forward solo acepta operaciones Forward.")
        return calcular_resultado_forward(
            operacion.monto,
            operacion.calcular_tc_forward(),
            operacion.tc_pactado,
        )


class CalculoNDF(EstrategiaCalculo):
    "Liquidacion de un NDF = monto x (tc_fixing - tc_pactado)."

    def calcular(self, operacion) -> float:
        from modelos.operaciones import NDF

        if not isinstance(operacion, NDF):
            raise TypeError("La estrategia NDF solo acepta operaciones NDF.")
        if operacion.tc_fixing <= 0:
            raise ValueError("El NDF necesita un tipo de cambio fixing mayor a cero.")
        return calcular_liquidacion_ndf(
            operacion.monto,
            operacion.tc_fixing,
            operacion.tc_pactado,
        )