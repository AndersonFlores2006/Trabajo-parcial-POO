"""Pruebas de las validaciones y excepciones.

Responsable: Sergio.

Ejecutar desde la raíz del repositorio:

    python -m unittest discover -s tests -v
"""

import unittest

from servicios.validaciones import (
    DatoInvalidoError,
    validar_dni,
    validar_monto,
    validar_ruc,
    validar_texto,
)


class TestValidaciones(unittest.TestCase):
    def test_texto_vacio_lanza_error(self) -> None:
        # TODO (Sergio): comprobar que validar_texto("", "nombre") lanza DatoInvalidoError.
        raise NotImplementedError

    def test_dni_valido(self) -> None:
        # TODO (Sergio): comprobar que validar_dni("74125836") devuelve el DNI.
        raise NotImplementedError

    def test_dni_invalido(self) -> None:
        # TODO (Sergio): comprobar que un DNI con letras lanza DatoInvalidoError.
        raise NotImplementedError

    def test_ruc_valido(self) -> None:
        # TODO (Sergio): comprobar que validar_ruc("20100130204") es válido.
        raise NotImplementedError

    def test_monto_cero_lanza_error(self) -> None:
        # TODO (Sergio): comprobar que validar_monto(0) lanza DatoInvalidoError.
        raise NotImplementedError


if __name__ == "__main__":
    unittest.main()
