"""Pruebas de modelos, patrones y gestores (integración).

Ejecutar desde la raíz del repositorio:

    python -m unittest discover -s tests -v
"""

import unittest

from gestores import (
    GestorContrapartes,
    GestorMercado,
    GestorOperaciones,
    GestorPlantillas,
    GestorUsuarios,
)
from modelos.operaciones import NDF, Forward, Mercado
from modelos.plantillas import Plantilla
from patrones import CalculoForward, CalculoNDF, FabricaOperaciones
from servicios.validaciones import (
    CredencialesInvalidasError,
    DatoInvalidoError,
    NoEncontradoError,
)


class BaseOperaciones(unittest.TestCase):
    def setUp(self) -> None:
        self.usuarios = GestorUsuarios()
        self.trader = self.usuarios.registrar_trader(
            "74125836", "Carlos Ramos", "Trader FX", "trader123", "trader123"
        )
        self.contrapartes = GestorContrapartes()
        self.fenix = self.contrapartes.registrar(
            "Banco Fenix", "Banco", "20100130204", "Maria Lozano"
        )
        self.fabrica = FabricaOperaciones()
        self.mercado = Mercado(3.71, 0.055, 0.0425)

    def crear_forward(self, tc_pactado: float = 3.70) -> Forward:
        return self.fabrica.crear_operacion(
            "forward",
            contraparte=self.fenix,
            par_moneda="USD/PEN",
            monto=100000,
            tc_pactado=tc_pactado,
            fecha_operacion="01/12/2026",
            fecha_vencimiento="01/03/2027",
            trader=self.trader,
            mercado=self.mercado,
            dias=90,
        )

    def crear_ndf(self) -> NDF:
        return self.fabrica.crear_operacion(
            "ndf",
            contraparte=self.fenix,
            par_moneda="USD/PEN",
            monto=50000,
            tc_pactado=3.72,
            fecha_operacion="01/12/2026",
            fecha_vencimiento="01/03/2027",
            trader=self.trader,
            fecha_fixing="27/02/2027",
            tc_fixing=3.735,
        )


class TestUsuarios(BaseOperaciones):
    def test_admin_inicial_puede_autenticarse(self) -> None:
        admin = self.usuarios.autenticar("12345678", "admin123")
        self.assertEqual(admin.rol(), "administrador")

    def test_credenciales_incorrectas(self) -> None:
        with self.assertRaises(CredencialesInvalidasError):
            self.usuarios.autenticar("74125836", "otra")

    def test_trader_duplicado(self) -> None:
        with self.assertRaises(DatoInvalidoError):
            self.usuarios.registrar_trader("74125836", "X", "Y", "abcd", "abcd")

    def test_buscar_trader_no_muestra_contrasena(self) -> None:
        trader = self.usuarios.buscar_trader("74125836")
        self.assertNotIn("trader123", trader.mostrar_datos())

    def test_cambiar_contrasena(self) -> None:
        self.usuarios.cambiar_contrasena_por_dni("74125836", "trader123", "nueva123", "nueva123")
        self.assertEqual(self.usuarios.autenticar("74125836", "nueva123").dni, "74125836")


class TestContrapartes(BaseOperaciones):
    def test_buscar_por_ruc(self) -> None:
        self.assertEqual(self.contrapartes.buscar_por_ruc("20100130204").nombre, "BANCO FENIX")

    def test_ruc_inexistente(self) -> None:
        with self.assertRaises(NoEncontradoError):
            self.contrapartes.buscar_por_ruc("20999999999")


class TestOperaciones(BaseOperaciones):
    def test_fabrica_genera_ids(self) -> None:
        self.assertEqual(self.crear_forward().id_operacion, "FWD-001")
        self.assertEqual(self.crear_ndf().id_operacion, "NDF-001")
        self.assertEqual(self.crear_forward().id_operacion, "FWD-002")

    def test_fabrica_tipo_invalido(self) -> None:
        with self.assertRaises(ValueError):
            self.fabrica.crear_operacion("swap")

    def test_polimorfismo_resultado(self) -> None:
        fwd, ndf = self.crear_forward(), self.crear_ndf()
        esperado_fwd = 100000 * (self.mercado.calcular_tc_forward(90) - 3.70)
        self.assertAlmostEqual(fwd.calcular_resultado(), esperado_fwd)
        self.assertAlmostEqual(ndf.calcular_resultado(), 750.0)

    def test_estrategias(self) -> None:
        fwd, ndf = self.crear_forward(), self.crear_ndf()
        self.assertAlmostEqual(CalculoForward().calcular(fwd), fwd.calcular_resultado())
        self.assertAlmostEqual(CalculoNDF().calcular(ndf), 750.0)
        with self.assertRaises(TypeError):
            CalculoNDF().calcular(fwd)

    def test_registrar_buscar_y_comparar(self) -> None:
        gestor = GestorOperaciones()
        fwd, ndf = self.crear_forward(), self.crear_ndf()
        gestor.registrar(fwd)
        gestor.registrar(ndf)
        self.assertEqual(len(gestor.listar()), 2)
        self.assertIs(gestor.buscar("fwd-001"), fwd)
        comparacion = gestor.comparar("FWD-001", "NDF-001")
        self.assertIn("FWD-001", comparacion)
        self.assertIn("NDF-001", comparacion)

    def test_buscar_inexistente(self) -> None:
        with self.assertRaises(NoEncontradoError):
            GestorOperaciones().buscar("FWD-999")


class TestPlantillasYMercado(BaseOperaciones):
    def test_plantilla_codigo_y_clon(self) -> None:
        gestor = GestorPlantillas()
        original = Plantilla("FWD 90", self.fenix, "USD/PEN", 3.72, 90, "Forward")
        gestor.crear(original)
        self.assertEqual(original.codigo, "PLT-001")
        copia = gestor.buscar("PLT-001")
        self.assertIsNot(copia, original)
        self.assertEqual(copia.tc_pactado, 3.72)

    def test_plantilla_tipo_invalido(self) -> None:
        with self.assertRaises(DatoInvalidoError):
            GestorPlantillas().crear(Plantilla("X", None, "USD/PEN", 3.7, 30, "Swap"))

    def test_actualizar_mercado_no_altera_operaciones_previas(self) -> None:
        gestor = GestorMercado(3.71, 0.055, 0.0425)
        fwd = self.crear_forward()
        resultado_antes = fwd.calcular_resultado()
        gestor.actualizar(3.90, 0.06, 0.04)
        self.assertAlmostEqual(fwd.calcular_resultado(), resultado_antes)
        self.assertEqual(gestor.mercado.spot, 3.90)

    def test_mercado_tasa_invalida(self) -> None:
        with self.assertRaises(DatoInvalidoError):
            GestorMercado().actualizar(3.7, 2.0, 0.04)


if __name__ == "__main__":
    unittest.main()
