"""Pruebas de las validaciones y excepciones.

Responsable: Sergio.

Ejecutar desde la raíz del repositorio:

    python -m unittest discover -s tests -v
"""

import unittest

from servicios.validaciones import (
    DatoInvalidoError,
    validar_contrasena,
    validar_dni,
    validar_entero_positivo,
    validar_fecha,
    validar_monto,
    validar_rango_fechas,
    validar_ruc,
    validar_tasa,
    validar_texto,
    validar_tipo_cambio,
    validar_tipo_operacion,
)


class TestValidaciones(unittest.TestCase):
    def test_texto_vacio_lanza_error(self) -> None:
        with self.assertRaises(DatoInvalidoError):
            validar_texto("", "nombre")

    def test_texto_elimina_espacios(self) -> None:
        self.assertEqual(validar_texto("  Carlos  ", "nombre"), "Carlos")

    def test_dni_valido(self) -> None:
        self.assertEqual(validar_dni("74125836"), "74125836")

    def test_dni_invalido(self) -> None:
        with self.assertRaises(DatoInvalidoError):
            validar_dni("74A25836")

    def test_ruc_valido(self) -> None:
        self.assertEqual(validar_ruc("20100130204"), "20100130204")

    def test_ruc_invalido(self) -> None:
        with self.assertRaises(DatoInvalidoError):
            validar_ruc("123")

    def test_monto_cero_lanza_error(self) -> None:
        with self.assertRaises(DatoInvalidoError):
            validar_monto(0)

    def test_monto_negativo_lanza_error(self) -> None:
        with self.assertRaises(DatoInvalidoError):
            validar_monto(-100)

    def test_monto_texto_lanza_error(self) -> None:
        with self.assertRaises(DatoInvalidoError):
            validar_monto("cien")

    def test_monto_acepta_coma_decimal(self) -> None:
        self.assertEqual(validar_monto("1500,50"), 1500.5)

    def test_tipo_cambio_positivo(self) -> None:
        self.assertEqual(validar_tipo_cambio(3.71), 3.71)

    def test_tasa_fuera_de_rango(self) -> None:
        with self.assertRaises(DatoInvalidoError):
            validar_tasa(1.5)

    def test_fecha_valida(self) -> None:
        self.assertEqual(validar_fecha("13/11/2026"), "13/11/2026")

    def test_fecha_invalida(self) -> None:
        with self.assertRaises(DatoInvalidoError):
            validar_fecha("2026-11-13")

    def test_rango_fechas_invalido(self) -> None:
        with self.assertRaises(DatoInvalidoError):
            validar_rango_fechas("10/12/2026", "01/12/2026", "fecha de vencimiento")

    def test_entero_positivo(self) -> None:
        self.assertEqual(validar_entero_positivo("90", "días"), 90)
        with self.assertRaises(DatoInvalidoError):
            validar_entero_positivo("0", "días")

    def test_tipo_operacion(self) -> None:
        self.assertEqual(validar_tipo_operacion("NDF"), "ndf")
        with self.assertRaises(DatoInvalidoError):
            validar_tipo_operacion("swap")

    def test_contrasena_corta(self) -> None:
        with self.assertRaises(DatoInvalidoError):
            validar_contrasena("abc", "abc")

    def test_contrasenas_no_coinciden(self) -> None:
        with self.assertRaises(DatoInvalidoError):
            validar_contrasena("admin123", "admin124")


if __name__ == "__main__":
    unittest.main()
