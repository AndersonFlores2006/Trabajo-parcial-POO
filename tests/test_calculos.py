"""Pruebas de las fórmulas de negocio.

Responsable: Sergio.

Ejecutar desde la raíz del repositorio:

    python -m unittest discover -s tests -v
"""

import unittest

from servicios.calculos import (
    calcular_liquidacion_ndf,
    calcular_puntos_forward,
    calcular_resultado_forward,
    calcular_tc_forward,
)


class TestCalculos(unittest.TestCase):
    def test_tc_forward_es_spot_mas_puntos(self) -> None:
        # TODO (Sergio): comprobar que calcular_tc_forward(3.71, 0.005) == 3.715.
        raise NotImplementedError

    def test_puntos_forward_positivos(self) -> None:
        # TODO (Sergio): comprobar el resultado con tasas y días definidos.
        raise NotImplementedError

    def test_resultado_forward(self) -> None:
        # TODO (Sergio): comprobar monto × (tc_forward − tc_pactado).
        raise NotImplementedError

    def test_liquidacion_ndf(self) -> None:
        # TODO (Sergio): comprobar monto × (tc_fixing − tc_pactado).
        raise NotImplementedError


if __name__ == "__main__":
    unittest.main()
