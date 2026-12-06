"Formulas de negocio del simulador."

def calcular_puntos_forward(
    spot: float,
    tasa_local: float,
    tasa_extranjera: float,
    dias: int,
) -> float:
    """Calcula los puntos forward.

    Formula:
        puntos = spot x [ (1 + tasa_local x dias/360)
                          / (1 + tasa_extranjera x dias/360) - 1 ]

    Las tasas se reciben en decimal (por ejemplo, 0.055 para 5.5%).
    """
    if dias <= 0:
        raise ValueError("Los dias al vencimiento deben ser mayores a cero.")

    factor_local = 1 + tasa_local * dias / 360
    factor_extranjero = 1 + tasa_extranjera * dias / 360
    if factor_extranjero == 0:
        raise ValueError("La tasa extranjera produce un denominador invalido.")

    return spot * (factor_local / factor_extranjero - 1)


def calcular_tc_forward(spot: float, puntos: float) -> float:
    """Tipo de cambio forward = spot + puntos forward."""
    return spot + puntos


def calcular_resultado_forward(monto: float, tc_forward: float, tc_pactado: float) -> float:
    """Resultado Forward = monto x (tc_forward - tc_pactado)."""
    return monto * (tc_forward - tc_pactado)


def calcular_liquidacion_ndf(monto: float, tc_fixing: float, tc_pactado: float) -> float:
    """Liquidacion NDF = monto x (tc_fixing - tc_pactado)."""
    return monto * (tc_fixing - tc_pactado)
