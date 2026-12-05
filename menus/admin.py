"""Pantallas del perfil administrador.

Responsable: Enzo.
"""

from gestores import GestorContrapartes, GestorUsuarios
from servicios.validaciones import (
    ErrorSimulador,
    validar_dni,
    validar_ruc,
    validar_texto,
)

from .comunes import (
    LINEA,
    SUBRAYADO,
    confirmar,
    encabezado,
    leer_contrasena,
    leer_dato,
    leer_opcion,
    mostrar_error,
    mostrar_exito,
    pausa,
)


class MenuAdmin:
    """Menú y pantallas de administración."""

    def __init__(
        self,
        gestor_usuarios: GestorUsuarios,
        gestor_contrapartes: GestorContrapartes,
    ) -> None:
        self._gestor_usuarios = gestor_usuarios
        self._gestor_contrapartes = gestor_contrapartes

    def mostrar(self) -> bool:
        """Bucle del menú de administración.

        Devuelve True si el usuario eligió salir del programa y False si
        solo cerró sesión.

        =============================================================
            Administración Interna
        =============================================================

          [1] Creación de Contraparte
          [2] Creación de Trader
          [3] Consultar Contraparte
          [4] Consultar Trader
          [5] Cerrar sesión
          [0] Salir

        =============================================================
        Seleccione una opción: _
        """
        acciones = {
            "1": self.pantalla_registrar_contraparte,
            "2": self.pantalla_registrar_trader,
            "3": self.pantalla_consultar_contraparte,
            "4": self.pantalla_consultar_trader,
        }
        while True:
            encabezado("Administración Interna")
            print()
            print("  [1] Creación de Contraparte")
            print("  [2] Creación de Trader")
            print("  [3] Consultar Contraparte")
            print("  [4] Consultar Trader")
            print("  [5] Cerrar sesión")
            print("  [0] Salir")
            print()
            print(LINEA)
            opcion = leer_opcion(["0", "1", "2", "3", "4", "5"])
            if opcion == "5":
                mostrar_exito("Sesión cerrada.")
                return False
            if opcion == "0":
                return True
            acciones[opcion]()

    def pantalla_registrar_contraparte(self) -> None:
        """Registro de contraparte (HU-08).

        =============================================================
            REGISTRAR CONTRAPARTE
        =============================================================

        Ingrese los datos de la contraparte:

          Nombre      : BANCO FENIX
          Tipo        : BANCO
          RUC         : 20100130204
          Contacto    : MARIA LOZANO, 987654321

        =============================================================
        ¿Desea guardar la contraparte? (S/N): _
        """
        encabezado("REGISTRAR CONTRAPARTE")
        print("\nIngrese los datos de la contraparte:\n")
        nombre = leer_dato("Nombre  ", lambda v: validar_texto(v, "nombre"))
        tipo = leer_dato("Tipo    ", lambda v: validar_texto(v, "tipo"))
        ruc = leer_dato("RUC     ", validar_ruc)
        contacto = leer_dato("Contacto", lambda v: validar_texto(v, "contacto"))
        print(LINEA)
        if not confirmar("¿Desea guardar la contraparte?"):
            print("  Registro cancelado.")
            return
        try:
            contraparte = self._gestor_contrapartes.registrar(nombre, tipo, ruc, contacto)
            mostrar_exito(f"Contraparte {contraparte.nombre} registrada.")
        except ErrorSimulador as error:
            mostrar_error(error)
        pausa()

    def pantalla_registrar_trader(self) -> None:
        """Registro de trader (HU-07).

        =============================================================
            REGISTRAR TRADER
        =============================================================

        Ingrese los datos:

          DNI                  : 74125836
          Nombre completo      : CARLOS RAMOS
          Cargo                : TRADER FX
          Contraseña           : ********
          Confirmar contraseña : ********

        =============================================================
        ¿Desea guardar el trader? (S/N): _
        """
        encabezado("REGISTRAR TRADER")
        print("\nIngrese los datos:\n")
        dni = leer_dato("DNI                 ", validar_dni)
        nombre = leer_dato("Nombre completo     ", lambda v: validar_texto(v, "nombre completo"))
        cargo = leer_dato("Cargo               ", lambda v: validar_texto(v, "cargo"))
        contrasena = leer_contrasena("Contraseña          ")
        confirmacion = leer_contrasena("Confirmar contraseña")
        print(LINEA)
        if not confirmar("¿Desea guardar el trader?"):
            print("  Registro cancelado.")
            return
        try:
            trader = self._gestor_usuarios.registrar_trader(
                dni, nombre, cargo, contrasena, confirmacion
            )
            mostrar_exito(f"Trader {trader.nombre} registrado.")
        except ErrorSimulador as error:
            mostrar_error(error)
        pausa()

    def pantalla_consultar_contraparte(self) -> None:
        """Consulta de contraparte por RUC (HU-15).

        =============================================================
            CONSULTAR CONTRAPARTE
        =============================================================

        Ingrese el RUC de la contraparte: 20100130204

        -------------------------------------------------------------
          Nombre      : BANCO FENIX
          Tipo        : BANCO
          RUC         : 20100130204
          Contacto    : MARIA LOZANO, 987654321
        =============================================================
        ¿Desea regresar? (S/N): _
        """
        while True:
            encabezado("CONSULTAR CONTRAPARTE")
            print()
            ruc = leer_dato("Ingrese el RUC de la contraparte", validar_ruc)
            print(SUBRAYADO)
            try:
                c = self._gestor_contrapartes.buscar_por_ruc(ruc)
                print(f"  Nombre      : {c.nombre}")
                print(f"  Tipo        : {c.tipo}")
                print(f"  RUC         : {c.ruc}")
                print(f"  Contacto    : {c.contacto}")
            except ErrorSimulador as error:
                mostrar_error(error)
            print(LINEA)
            if confirmar("¿Desea regresar?"):
                return

    def pantalla_consultar_trader(self) -> None:
        """Consulta de trader por DNI (HU-16).

        =============================================================
            CONSULTAR TRADER
        =============================================================

        Ingrese el DNI de trader: 74125836

        -------------------------------------------------------------
          DNI             : 74125836
          Nombre completo : CARLOS RAMOS
          Cargo           : TRADER FX
        =============================================================
        ¿Desea regresar? (S/N): _
        """
        while True:
            encabezado("CONSULTAR TRADER")
            print()
            dni = leer_dato("Ingrese el DNI de trader", validar_dni)
            print(SUBRAYADO)
            try:
                t = self._gestor_usuarios.buscar_trader(dni)
                print(f"  DNI             : {t.dni}")
                print(f"  Nombre completo : {t.nombre}")
                print(f"  Cargo           : {t.cargo}")
            except ErrorSimulador as error:
                mostrar_error(error)
            print(LINEA)
            if confirmar("¿Desea regresar?"):
                return
