"Pruebas del flujo del menu del trader (entradas simuladas por teclado)."

import contextlib
import io
import unittest
from datetime import datetime, timedelta
from unittest.mock import patch

from gestores import (
    GestorContrapartes,
    GestorMercado,
    GestorOperaciones,
    GestorPlantillas,
    GestorUsuarios,
)
from menus.trader import MenuTrader
from modelos.plantillas import Plantilla
from servicios.validaciones import NoEncontradoError
from patrones import FabricaOperaciones


def en_dias(dias: int) -> str:
    return (datetime.now() + timedelta(days=dias)).strftime("%d/%m/%Y")


class PruebaMenu(unittest.TestCase):
    def setUp(self) -> None:
        self.operaciones = GestorOperaciones()
        self.plantillas = GestorPlantillas()
        self.contrapartes = GestorContrapartes()
        self.mercado = GestorMercado()
        self.fabrica = FabricaOperaciones()
        # Las contrapartes las registra el administrador; el trader solo puede usarlas.
        self.contrapartes.registrar("Empresa ABC S.A.C.", "EXPORTADOR", "20100130204", "MARIA LOPEZ")
        self.contrapartes.registrar("Importadora XYZ E.I.R.L.", "IMPORTADOR", "20512345678", "JOSE PEREZ")
        trader = GestorUsuarios().buscar_trader("74125836")
        self.menu = MenuTrader(
            self.operaciones, self.plantillas, self.contrapartes, self.mercado, trader, self.fabrica
        )

    def ejecutar(self, pantalla, entradas: list[str]) -> str:
        "Ejecuta una pantalla con las entradas dadas y comprueba que las consuma todas."
        cola = iter(entradas)
        salida = io.StringIO()
        with patch("builtins.input", lambda *_: next(cola)), contextlib.redirect_stdout(salida):
            pantalla()
        self.assertEqual(list(cola), [], "sobraron entradas: la pantalla pidio menos datos")
        return salida.getvalue()

    def forward(self, guardar: str = "S", monto: list[str] | None = None) -> list[str]:
        return [
            "Empresa ABC S.A.C.", "", *(monto or ["100000"]), "3.70", "", en_dias(90),
            "S", "", guardar, "",
        ]

    def ndf(self, guardar: str = "S") -> list[str]:
        return [
            "Importadora XYZ E.I.R.L.", "", "50000", "3.72", "", en_dias(90),
            en_dias(88), "3.735", guardar, "",
        ]


class TestRegistroDeOperaciones(PruebaMenu):
    def test_registra_un_forward_con_id_de_la_fabrica(self) -> None:
        salida = self.ejecutar(self.menu.pantalla_registrar_forward, self.forward())
        operacion = self.operaciones.buscar("FWD-001")
        self.assertEqual(operacion.tipo, "Forward")
        self.assertAlmostEqual(operacion.calcular_resultado(), 2147.19, delta=1.0)
        self.assertIn("ID asignado", salida)
        self.assertIn("Operacion registrada: FWD-001", salida)

    def test_registra_un_ndf_con_su_liquidacion(self) -> None:
        salida = self.ejecutar(self.menu.pantalla_registrar_ndf, self.ndf())
        operacion = self.operaciones.buscar("NDF-001")
        self.assertAlmostEqual(operacion.calcular_resultado(), 750.0, places=2)
        self.assertIn("a favor del cliente", salida)

    def test_cancelar_no_guarda_ni_gasta_el_id(self) -> None:
        self.ejecutar(self.menu.pantalla_registrar_forward, self.forward(guardar="N"))
        self.assertEqual(self.operaciones.listar(), [])
        self.ejecutar(self.menu.pantalla_registrar_forward, self.forward())
        self.assertEqual([o.id_operacion for o in self.operaciones.listar()], ["FWD-001"])

    def test_ids_consecutivos_por_tipo(self) -> None:
        self.ejecutar(self.menu.pantalla_registrar_forward, self.forward())
        self.ejecutar(self.menu.pantalla_registrar_ndf, self.ndf())
        self.ejecutar(self.menu.pantalla_registrar_forward, self.forward())
        self.assertEqual(
            [o.id_operacion for o in self.operaciones.listar()], ["FWD-001", "NDF-001", "FWD-002"]
        )

    def test_un_monto_negativo_se_vuelve_a_pedir_sin_cerrar_el_programa(self) -> None:
        self.ejecutar(self.menu.pantalla_registrar_forward, self.forward(monto=["-500", "100000"]))
        self.assertEqual(self.operaciones.buscar("FWD-001").monto, 100000.0)

    def test_vencimiento_anterior_a_la_operacion_se_rechaza(self) -> None:
        # cliente, par, monto, tc, fecha operacion, vencimiento (pasado), entrega, spot
        entradas = ["Empresa ABC S.A.C.", "", "100000", "3.70", "", en_dias(-5), "S", ""]
        with self.assertRaises(ValueError):
            self.ejecutar(self.menu.pantalla_registrar_forward, entradas)
        self.assertEqual(self.operaciones.listar(), [])
        self.assertEqual(self.fabrica.siguiente_id("FWD"), "FWD-001")


class TestPlantillas(PruebaMenu):
    def setUp(self) -> None:
        super().setUp()
        self.plantillas.crear(Plantilla("Forward Exportadores", None, "USD/PEN", 3.715, 90, "Forward"))
        self.plantillas.crear(Plantilla("NDF Importadores", None, "USD/PEN", 3.72, 90, "NDF"))

    def test_aplicar_plantilla_forward_ajustando_el_tc_no_altera_la_original(self) -> None:
        entradas = ["1", "3.80", "Empresa ABC S.A.C.", "100000", "", "", "S", ""]
        self.ejecutar(self.menu.pantalla_aplicar_plantilla, entradas)
        operacion = self.operaciones.buscar("FWD-001")
        self.assertEqual(operacion.tc_pactado, 3.80)
        self.assertEqual(operacion.dias, 90)
        self.assertEqual(self.plantillas.buscar("PLT-001").tc_pactado, 3.715)

    def test_aplicar_plantilla_ndf_mantiene_el_tc_si_no_se_ajusta(self) -> None:
        entradas = ["2", "", "Importadora XYZ E.I.R.L.", "50000", "", en_dias(88), "3.735", "S", ""]
        self.ejecutar(self.menu.pantalla_aplicar_plantilla, entradas)
        operacion = self.operaciones.buscar("NDF-001")
        self.assertEqual(operacion.tc_pactado, 3.72)
        self.assertAlmostEqual(operacion.calcular_resultado(), 750.0, places=2)

    def test_vencimiento_sugerido_a_partir_de_los_dias_de_la_plantilla(self) -> None:
        entradas = ["1", "", "Empresa ABC S.A.C.", "100000", "", "", "S", ""]
        self.ejecutar(self.menu.pantalla_aplicar_plantilla, entradas)
        self.assertEqual(self.operaciones.buscar("FWD-001").fecha_vencimiento, en_dias(90))


class TestContrapartesNoSeCreanAutomaticamente(PruebaMenu):
    def test_forward_con_cliente_inexistente_se_rechaza_y_no_crea_nada(self) -> None:
        with self.assertRaises(NoEncontradoError):
            self.ejecutar(self.menu.pantalla_registrar_forward, ["Empresa Fantasma S.A.", "N"])
        self.assertEqual(len(self.contrapartes.listar()), 2)
        self.assertEqual(self.operaciones.listar(), [])

    def test_ndf_con_cliente_inexistente_se_rechaza_y_no_crea_nada(self) -> None:
        with self.assertRaises(NoEncontradoError):
            self.ejecutar(self.menu.pantalla_registrar_ndf, ["Empresa Fantasma S.A.", "N"])
        self.assertEqual(len(self.contrapartes.listar()), 2)

    def test_plantilla_con_cliente_inexistente_se_rechaza_y_no_crea_nada(self) -> None:
        self.plantillas.crear(Plantilla("Forward Exportadores", None, "USD/PEN", 3.715, 90, "Forward"))
        with self.assertRaises(NoEncontradoError):
            self.ejecutar(self.menu.pantalla_aplicar_plantilla, ["1", "", "Empresa Fantasma S.A.", "N"])
        self.assertEqual(len(self.contrapartes.listar()), 2)
        self.assertEqual(self.operaciones.listar(), [])

    def test_puede_reintentar_con_un_nombre_registrado(self) -> None:
        salida = self.ejecutar(
            self.menu.pantalla_registrar_forward, ["Empresa Fantasma S.A.", "S", *self.forward()]
        )
        self.assertIn("La contraparte no esta registrada", salida)
        self.assertIn("Empresa ABC S.A.C. (RUC 20100130204)", salida)
        self.assertEqual(self.operaciones.buscar("FWD-001").contraparte.ruc, "20100130204")
        self.assertEqual(len(self.contrapartes.listar()), 2)

    def test_el_nombre_registrado_no_distingue_mayusculas(self) -> None:
        entradas = self.forward()
        entradas[0] = "empresa abc s.a.c."
        self.ejecutar(self.menu.pantalla_registrar_forward, entradas)
        self.assertEqual(self.operaciones.buscar("FWD-001").contraparte.nombre, "Empresa ABC S.A.C.")


if __name__ == "__main__":
    unittest.main()
