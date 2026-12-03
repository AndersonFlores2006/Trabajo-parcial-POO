"""Fórmulas de negocio del simulador.

Responsable: Sergio.

Estas funciones son la base de los cálculos y deben ser probadas en
tests/test_calculos.py.
"""


def calcular_puntos_forward(
    spot: float,
    tasa_local: float,
    tasa_extranjera: float,
    dias: int,
) -> float:
    """Calcula los puntos forward.

    Fórmula:
        puntos = spot × [ (1 + tasa_local × dias/360)
                          / (1 + tasa_extranjera × dias/360) − 1 ]

    Las tasas se reciben en decimal (por ejemplo, 0.055 para 5.5%).
    """
    # TODO (Sergio): implementar.
    raise NotImplementedError


def calcular_tc_forward(spot: float, puntos: float) -> float:
    """Tipo de cambio forward = spot + puntos forward."""
    # TODO (Sergio): implementar.
    raise NotImplementedError


def calcular_resultado_forward(monto: float, tc_forward: float, tc_pactado: float) -> float:
    """Resultado Forward = monto × (tc_forward − tc_pactado)."""
    # TODO (Sergio): implementar.
    raise NotImplementedError


def calcular_liquidacion_ndf(monto: float, tc_fixing: float, tc_pactado: float) -> float:
    """Liquidación NDF = monto × (tc_fixing − tc_pactado)."""
    # TODO (Sergio): implementar.
    raise NotImplementedError
