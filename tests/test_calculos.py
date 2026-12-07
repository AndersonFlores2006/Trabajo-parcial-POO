"Pruebas de las formulas de negocio."

import unittest

from servicios.calculos import (
    calcular_liquidacion_ndf,
    calcular_puntos_forward,
    calcular_resultado_forward,
    calcular_tc_forward,
)

class TestCalculos(unittest.TestCase):
    def test_tc_forward_es_spot_mas_puntos(self) -> None:
        self.assertAlmostEqual(calcular_tc_forward(3.71, 0.005), 3.715)

    def test_puntos_forward_positivos(self) -> None:
        puntos = calcular_puntos_forward(3.71, 0.055, 0.0425, 90)
        self.assertGreater(puntos, 0)
        self.assertAlmostEqual(puntos, 3.71 * ((1 + 0.055 * 90 / 360) / (1 + 0.0425 * 90 / 360) - 1))

    def test_puntos_forward_requiere_dias_positivos(self) -> None:
        with self.assertRaises(ValueError):
            calcular_puntos_forward(3.71, 0.055, 0.0425, 0)

    def test_resultado_forward(self) -> None:
        self.assertAlmostEqual(calcular_resultado_forward(100000, 3.72, 3.70), 2000.0)

    def test_liquidacion_ndf(self) -> None:
        self.assertAlmostEqual(calcular_liquidacion_ndf(50000, 3.735, 3.72), 750.0)

    def test_liquidacion_ndf_negativa(self) -> None:
        self.assertAlmostEqual(calcular_liquidacion_ndf(50000, 3.70, 3.72), -1000.0)


if __name__ == "__main__":
    unittest.main()
