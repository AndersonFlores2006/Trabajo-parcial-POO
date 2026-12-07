"Pruebas de los patrones Factory Method y Strategy."

import unittest

from modelos.operaciones import Forward, Mercado, NDF, Operacion
from modelos.personas import Contraparte, Trader
from patrones import (
    CalculoForward,
    CalculoNDF,
    EstrategiaCalculo,
    FabricaOperaciones,
)


def datos_base() -> dict:
    return dict(
        contraparte=Contraparte("Empresa ABC S.A.C.", "EXPORTADOR", "20100130204", "MARIA LOPEZ"),
        par_moneda="USD/PEN",
        monto=100000.0,
        tc_pactado=3.70,
        fecha_operacion="01/12/2026",
        fecha_vencimiento="01/03/2027",
        trader=Trader("74125836", "CARLOS RAMOS", "TRADER FX", "trader123"),
    )


def crear_forward(fabrica: FabricaOperaciones, **extra) -> Forward:
    return fabrica.crear_operacion(
        "forward", mercado=Mercado(3.71, 0.055, 0.0425), dias=90, **datos_base(), **extra
    )


def crear_ndf(fabrica: FabricaOperaciones, **extra) -> NDF:
    return fabrica.crear_operacion(
        "ndf", fecha_fixing="01/03/2027", tc_fixing=3.735, **datos_base(), **extra
    )


class TestFabricaOperaciones(unittest.TestCase):
    def setUp(self) -> None:
        self.fabrica = FabricaOperaciones()

    def test_crea_forward_y_ndf(self) -> None:
        self.assertIsInstance(crear_forward(self.fabrica), Forward)
        self.assertIsInstance(crear_ndf(self.fabrica), NDF)

    def test_el_tipo_no_distingue_mayusculas_ni_espacios(self) -> None:
        operacion = self.fabrica.crear_operacion(
            "  NDF ", fecha_fixing="01/03/2027", tc_fixing=3.7, **datos_base()
        )
        self.assertIsInstance(operacion, NDF)

    def test_tipo_invalido_lanza_error(self) -> None:
        with self.assertRaises(ValueError):
            self.fabrica.crear_operacion("swap", **datos_base())

    def test_genera_ids_consecutivos_por_tipo(self) -> None:
        self.assertEqual(crear_forward(self.fabrica).id_operacion, "FWD-001")
        self.assertEqual(crear_forward(self.fabrica).id_operacion, "FWD-002")
        self.assertEqual(crear_ndf(self.fabrica).id_operacion, "NDF-001")
        self.assertEqual(crear_forward(self.fabrica).id_operacion, "FWD-003")

    def test_respeta_un_id_explicito_sin_consumir_el_contador(self) -> None:
        operacion = crear_forward(self.fabrica, id_operacion="FWD-900")
        self.assertEqual(operacion.id_operacion, "FWD-900")
        self.assertEqual(crear_forward(self.fabrica).id_operacion, "FWD-001")

    def test_revertir_id_libera_el_ultimo(self) -> None:
        operacion = crear_forward(self.fabrica)
        self.fabrica.revertir_id(operacion)
        self.assertEqual(crear_forward(self.fabrica).id_operacion, "FWD-001")

    def test_revertir_id_no_toca_un_id_que_no_es_el_ultimo(self) -> None:
        primera = crear_forward(self.fabrica)
        crear_forward(self.fabrica)
        self.fabrica.revertir_id(primera)
        self.assertEqual(crear_forward(self.fabrica).id_operacion, "FWD-003")


class TestEstrategiaCalculo(unittest.TestCase):
    def setUp(self) -> None:
        self.fabrica = FabricaOperaciones()

    def test_estrategia_es_abstracta(self) -> None:
        with self.assertRaises(TypeError):
            EstrategiaCalculo()

    def test_cada_operacion_trae_su_estrategia_por_defecto(self) -> None:
        self.assertIsInstance(crear_forward(self.fabrica).estrategia, CalculoForward)
        self.assertIsInstance(crear_ndf(self.fabrica).estrategia, CalculoNDF)

    def test_forward_delega_el_resultado_en_su_estrategia(self) -> None:
        forward = crear_forward(self.fabrica)
        self.assertAlmostEqual(forward.calcular_resultado(), 2147.19, places=2)
        self.assertAlmostEqual(forward.calcular_resultado(), forward.estrategia.calcular(forward))

    def test_ndf_delega_la_liquidacion_en_su_estrategia(self) -> None:
        ndf = crear_ndf(self.fabrica)
        self.assertAlmostEqual(ndf.calcular_resultado(), 3500.0, places=2)
        self.assertAlmostEqual(ndf.calcular_liquidacion(), ndf.calcular_resultado())

    def test_estrategia_forward_rechaza_un_ndf(self) -> None:
        with self.assertRaises(TypeError):
            CalculoForward().calcular(crear_ndf(self.fabrica))

    def test_estrategia_ndf_rechaza_un_forward(self) -> None:
        with self.assertRaises(TypeError):
            CalculoNDF().calcular(crear_forward(self.fabrica))

    def test_se_puede_cambiar_la_estrategia_sin_tocar_la_operacion(self) -> None:
        class Fija(EstrategiaCalculo):
            def calcular(self, operacion) -> float:
                return 42.0

        forward = crear_forward(self.fabrica)
        forward.cambiar_estrategia(Fija())
        self.assertEqual(forward.calcular_resultado(), 42.0)

    def test_cambiar_estrategia_rechaza_objetos_que_no_son_estrategia(self) -> None:
        with self.assertRaises(TypeError):
            crear_forward(self.fabrica).cambiar_estrategia("no soy una estrategia")

    def test_ndf_sin_tc_fixing_lanza_error(self) -> None:
        ndf = self.fabrica.crear_operacion(
            "ndf", fecha_fixing="01/03/2027", tc_fixing=0.0, **datos_base()
        )
        with self.assertRaises(ValueError):
            ndf.calcular_resultado()

    def test_forward_sin_mercado_lanza_error(self) -> None:
        forward = self.fabrica.crear_operacion("forward", dias=90, **datos_base())
        with self.assertRaises(ValueError):
            forward.calcular_resultado()

    def test_operacion_es_abstracta(self) -> None:
        with self.assertRaises(TypeError):
            Operacion(**datos_base(), id_operacion="X-001")


if __name__ == "__main__":
    unittest.main()
