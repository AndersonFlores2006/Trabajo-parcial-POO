"""Fórmulas de negocio del simulador.

Responsable: Sergio.

Estas funciones son la base de los cálculos y se prueban en
tests/test_calculos.py.
"""

from datetime import datetime

FORMATO_FECHA = "%d/%m/%Y"
BASE_DIAS = 360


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
    if dias <= 0:
        raise ValueError("Los días al vencimiento deben ser mayores a cero.")

    factor_local = 1 + tasa_local * dias / BASE_DIAS
    factor_extranjero = 1 + tasa_extranjera * dias / BASE_DIAS
    if factor_extranjero == 0:
        raise ValueError("La tasa extranjera produce un denominador inválido.")

    return spot * (factor_local / factor_extranjero - 1)


def calcular_tc_forward(spot: float, puntos: float) -> float:
    """Tipo de cambio forward = spot + puntos forward."""
    return spot + puntos


def calcular_resultado_forward(monto: float, tc_forward: float, tc_pactado: float) -> float:
    """Resultado Forward = monto × (tc_forward − tc_pactado)."""
    return monto * (tc_forward - tc_pactado)


def calcular_liquidacion_ndf(monto: float, tc_fixing: float, tc_pactado: float) -> float:
    """Liquidación NDF = monto × (tc_fixing − tc_pactado)."""
    return monto * (tc_fixing - tc_pactado)


def calcular_dias_entre(fecha_inicio: str, fecha_fin: str) -> int:
    """Días calendario entre dos fechas con formato dd/mm/aaaa.

    Se usa para obtener el plazo de un Forward a partir de la fecha de
    operación y la fecha de vencimiento.
    """
    inicio = datetime.strptime(fecha_inicio.strip(), FORMATO_FECHA)
    fin = datetime.strptime(fecha_fin.strip(), FORMATO_FECHA)
    return (fin - inicio).days
