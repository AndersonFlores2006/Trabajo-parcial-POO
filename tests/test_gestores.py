"""Pruebas de los gestores del sistema."""

import unittest

from gestores.contrapartes import GestorContrapartes
from servicios.validaciones import NoEncontradoError


class TestGestorContrapartes(unittest.TestCase):
    def test_buscar_contraparte_inexistente_lanza_error_sin_crearla(self) -> None:
        gestor = GestorContrapartes()

        with self.assertRaisesRegex(NoEncontradoError, "Debe registrarla"):
            gestor.buscar_por_nombre("Cliente inexistente")

        self.assertEqual(gestor.listar(), [])


if __name__ == "__main__":
    unittest.main()
