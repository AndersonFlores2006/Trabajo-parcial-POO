"Pruebas de las plantillas, la sesion y los datos de mercado."

import unittest

from gestores import GestorMercado, Sesion
from modelos.operaciones import Mercado
from modelos.personas import Administrador, Contraparte, Trader
from modelos.plantillas import Plantilla
from servicios.validaciones import DatoInvalidoError


class TestPlantilla(unittest.TestCase):
    def setUp(self) -> None:
        contraparte = Contraparte("Empresa ABC S.A.C.", "EXPORTADOR", "20100130204", "MARIA LOPEZ")
        self.original = Plantilla("Forward Exportadores", contraparte, "USD/PEN", 3.715, 90, "Forward")

    def test_clonar_devuelve_una_copia_independiente(self) -> None:
        copia = self.original.clonar()
        self.assertIsNot(copia, self.original)
        copia.tc_pactado = 3.80
        self.assertEqual(copia.tc_pactado, 3.80)
        self.assertEqual(self.original.tc_pactado, 3.715)

    def test_la_copia_conserva_los_datos(self) -> None:
        copia = self.original.clonar()
        self.assertEqual(copia.nombre, self.original.nombre)
        self.assertEqual(copia.dias_vencimiento, 90)
        self.assertEqual(copia.tipo_operacion, "Forward")
        self.assertIs(copia.contraparte, self.original.contraparte)

    def test_tc_pactado_rechaza_valores_invalidos(self) -> None:
        with self.assertRaises(DatoInvalidoError):
            self.original.tc_pactado = -1
        self.assertEqual(self.original.tc_pactado, 3.715)


class TestMercado(unittest.TestCase):
    def test_puntos_y_tc_forward(self) -> None:
        mercado = Mercado(3.71, 0.055, 0.0425)
        self.assertAlmostEqual(mercado.calcular_puntos_forward(90), 0.011472, places=6)
        self.assertAlmostEqual(mercado.calcular_tc_forward(90), 3.721472, places=6)

    def test_dias_no_positivos_lanzan_error(self) -> None:
        with self.assertRaises(ValueError):
            Mercado(3.71, 0.055, 0.0425).calcular_puntos_forward(0)

    def test_gestor_actualiza_y_valida(self) -> None:
        gestor = GestorMercado()
        gestor.actualizar(3.80, 0.06, 0.04)
        self.assertEqual(gestor.mercado.spot, 3.80)
        with self.assertRaises(DatoInvalidoError):
            gestor.actualizar(-1, 0.06, 0.04)
        self.assertEqual(gestor.mercado.spot, 3.80)

    def test_crear_mercado_con_spot_no_modifica_el_vigente(self) -> None:
        gestor = GestorMercado()
        otro = gestor.crear_mercado_con_spot(3.90)
        self.assertEqual(otro.spot, 3.90)
        self.assertEqual(gestor.mercado.spot, 3.71)


class TestSesionSingleton(unittest.TestCase):
    def test_obtener_devuelve_siempre_la_misma_instancia(self) -> None:
        self.assertIs(Sesion.obtener(), Sesion.obtener())

    def test_iniciar_y_cerrar(self) -> None:
        sesion = Sesion.obtener()
        sesion.iniciar(Administrador("70000001", "ADMIN", "admin123"))
        self.assertTrue(sesion.esta_activa)
        sesion.cerrar()
        self.assertFalse(sesion.esta_activa)


class TestUsuarios(unittest.TestCase):
    def test_roles(self) -> None:
        self.assertEqual(Administrador("70000001", "A", "clave").rol(), "administrador")
        self.assertEqual(Trader("74125836", "T", "FX", "clave").rol(), "trader")


if __name__ == "__main__":
    unittest.main()
