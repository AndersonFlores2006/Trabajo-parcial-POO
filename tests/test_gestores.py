"Pruebas de los gestores de datos."

import unittest

from gestores import (
    GestorContrapartes,
    GestorOperaciones,
    GestorPlantillas,
    GestorUsuarios,
)
from modelos.operaciones import Mercado
from modelos.plantillas import Plantilla
from patrones import FabricaOperaciones
from servicios.validaciones import (
    CredencialesInvalidasError,
    DatoInvalidoError,
    NoEncontradoError,
)


class TestGestorUsuarios(unittest.TestCase):
    def setUp(self) -> None:
        self.gestor = GestorUsuarios()

    def test_autentica_con_credenciales_correctas(self) -> None:
        self.assertEqual(self.gestor.autenticar("70000001", "admin123").rol(), "administrador")
        self.assertEqual(self.gestor.autenticar("74125836", "trader123").rol(), "trader")

    def test_rechaza_credenciales_incorrectas(self) -> None:
        with self.assertRaises(CredencialesInvalidasError):
            self.gestor.autenticar("70000001", "mala")

    def test_registra_trader_y_rechaza_dni_repetido(self) -> None:
        self.gestor.registrar_trader("11112222", "ANA DIAZ", "TRADER", "clave1", "clave1")
        with self.assertRaises(DatoInvalidoError):
            self.gestor.registrar_trader("11112222", "OTRA", "TRADER", "clave1", "clave1")

    def test_registrar_trader_exige_confirmar_la_contrasena(self) -> None:
        with self.assertRaises(DatoInvalidoError):
            self.gestor.registrar_trader("11112222", "ANA DIAZ", "TRADER", "clave1", "clave2")

    def test_buscar_trader_inexistente(self) -> None:
        with self.assertRaises(NoEncontradoError):
            self.gestor.buscar_trader("99999999")

    def test_cambiar_contrasena(self) -> None:
        usuario = self.gestor.autenticar("74125836", "trader123")
        self.gestor.cambiar_contrasena(usuario, "trader123", "nueva123", "nueva123")
        self.gestor.autenticar("74125836", "nueva123")
        with self.assertRaises(CredencialesInvalidasError):
            self.gestor.autenticar("74125836", "trader123")


class TestGestorContrapartes(unittest.TestCase):
    def setUp(self) -> None:
        self.gestor = GestorContrapartes()
        self.gestor.registrar("Empresa ABC S.A.C.", "EXPORTADOR", "20100130204", "MARIA LOPEZ")

    def test_busca_por_ruc_y_por_nombre(self) -> None:
        self.assertEqual(self.gestor.buscar_por_ruc("20100130204").nombre, "Empresa ABC S.A.C.")
        self.assertEqual(self.gestor.buscar_por_nombre("empresa abc s.a.c.").ruc, "20100130204")

    def test_rechaza_ruc_repetido(self) -> None:
        with self.assertRaises(DatoInvalidoError):
            self.gestor.registrar("Otra", "TIPO", "20100130204", "ALGUIEN")

    def test_ruc_inexistente(self) -> None:
        with self.assertRaises(NoEncontradoError):
            self.gestor.buscar_por_ruc("20999999999")

    def test_nombre_inexistente_lanza_error_y_no_crea_la_contraparte(self) -> None:
        with self.assertRaises(NoEncontradoError):
            self.gestor.buscar_por_nombre("Empresa Fantasma S.A.")
        self.assertEqual(len(self.gestor.listar()), 1)

    def test_no_existe_la_creacion_automatica(self) -> None:
        self.assertFalse(hasattr(GestorContrapartes, "obtener_o_crear"))


class TestGestorPlantillas(unittest.TestCase):
    def test_asigna_codigos_y_rechaza_nombres_repetidos(self) -> None:
        gestor = GestorPlantillas()
        gestor.crear(Plantilla("Uno", None, "USD/PEN", 3.7, 30, "Forward"))
        gestor.crear(Plantilla("Dos", None, "USD/PEN", 3.7, 60, "NDF"))
        self.assertEqual([p.codigo for p in gestor.listar()], ["PLT-001", "PLT-002"])
        with self.assertRaises(DatoInvalidoError):
            gestor.crear(Plantilla("uno", None, "USD/PEN", 3.7, 30, "Forward"))


class TestGestorOperaciones(unittest.TestCase):
    def setUp(self) -> None:
        contrapartes = GestorContrapartes()
        contraparte = contrapartes.registrar("Empresa ABC S.A.C.", "EXPORTADOR", "20100130204", "MARIA")
        trader = GestorUsuarios().buscar_trader("74125836")
        fabrica = FabricaOperaciones()
        comunes = dict(
            contraparte=contraparte, par_moneda="USD/PEN", monto=100000.0, tc_pactado=3.70,
            fecha_operacion="01/12/2026", fecha_vencimiento="01/03/2027", trader=trader,
        )
        self.forward = fabrica.crear_operacion(
            "forward", mercado=Mercado(3.71, 0.055, 0.0425), dias=90, **comunes
        )
        self.ndf = fabrica.crear_operacion("ndf", fecha_fixing="01/03/2027", tc_fixing=3.735, **comunes)
        self.gestor = GestorOperaciones()
        self.gestor.registrar(self.forward)
        self.gestor.registrar(self.ndf)

    def test_lista_y_busca_sin_distinguir_mayusculas(self) -> None:
        self.assertEqual(len(self.gestor.listar()), 2)
        self.assertIs(self.gestor.buscar("fwd-001"), self.forward)

    def test_rechaza_id_repetido(self) -> None:
        with self.assertRaises(DatoInvalidoError):
            self.gestor.registrar(self.forward)

    def test_rechaza_objetos_que_no_son_operaciones(self) -> None:
        with self.assertRaises(TypeError):
            self.gestor.registrar("FWD-009")

    def test_busqueda_inexistente(self) -> None:
        with self.assertRaises(NoEncontradoError):
            self.gestor.buscar("FWD-999")

    def test_comparar_muestra_los_resultados_de_ambas(self) -> None:
        tabla = self.gestor.comparar("FWD-001", "NDF-001")
        self.assertIn("2,147.19 PEN", tabla)
        self.assertIn("3,500.00 PEN", tabla)
        self.assertIn("Por diferencias", tabla)


if __name__ == "__main__":
    unittest.main()
