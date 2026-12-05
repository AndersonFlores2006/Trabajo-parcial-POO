"""Pantallas de acceso al sistema.

Responsable: Enzo.
"""

from gestores import (
    GestorContrapartes,
    GestorMercado,
    GestorOperaciones,
    GestorPlantillas,
    GestorUsuarios,
    Sesion,
)
from modelos.personas import Administrador
from patrones import FabricaOperaciones
from servicios.validaciones import ErrorSimulador, validar_dni

from .admin import MenuAdmin
from .comunes import (
    APP,
    LINEA,
    SUBRAYADO,
    confirmar,
    encabezado,
    leer_contrasena,
    leer_dato,
    leer_opcion,
    mostrar_error,
    mostrar_exito,
)
from .trader import MenuTrader


class MenuLogin:
    """Pantallas de inicio de sesión y cambio de contraseña."""

    def __init__(
        self,
        gestor_usuarios: GestorUsuarios,
        gestor_contrapartes: GestorContrapartes,
        gestor_operaciones: GestorOperaciones,
        gestor_plantillas: GestorPlantillas,
        gestor_mercado: GestorMercado | None = None,
    ) -> None:
        self._gestor_usuarios = gestor_usuarios
        self._gestor_contrapartes = gestor_contrapartes
        self._gestor_operaciones = gestor_operaciones
        self._gestor_plantillas = gestor_plantillas
        self._gestor_mercado = gestor_mercado or GestorMercado()
        self._fabrica = FabricaOperaciones()
        self._sesion = Sesion.obtener()

    def iniciar(self) -> None:
        """Bucle principal de inicio de sesión (HU-06)."""
        while True:
            opcion = self.pantalla_inicio_sesion()
            if opcion == "2":
                print("\nGracias por usar el simulador. ¡Hasta pronto!")
                return
            if opcion == "3":
                self.pantalla_cambio_contrasena()
                continue
            if self._ingresar_al_menu():
                print("\nGracias por usar el simulador. ¡Hasta pronto!")
                return

    def pantalla_inicio_sesion(self) -> str:
        """Pantalla de inicio de sesión.

        =============================================================
            Mesa de Trading FWD/NDF – Dólares USD/PEN
        =============================================================
                    INICIO DE SESIÓN

        Ingrese sus credenciales:

          DNI        : 74125836
          Contraseña : ********

        -------------------------------------------------------------
        ¿Qué acción desea aplicar?

        1. Ingresar
        2. Cerrar
        3. Cambiar contraseña
        """
        print()
        print(LINEA)
        print(f"    {APP}")
        print(LINEA)
        print("                INICIO DE SESIÓN\n")
        print(SUBRAYADO)
        print("¿Qué acción desea aplicar?\n")
        print("  1. Ingresar")
        print("  2. Cerrar")
        print("  3. Cambiar contraseña")
        print(SUBRAYADO)
        opcion = leer_opcion(["1", "2", "3"])
        if opcion == "1":
            print("\nIngrese sus credenciales:\n")
            dni = leer_dato("DNI       ", validar_dni)
            contrasena = leer_contrasena("Contraseña")
            try:
                usuario = self._gestor_usuarios.autenticar(dni, contrasena)
            except ErrorSimulador as error:
                mostrar_error(error)
                return "0"
            self._sesion.iniciar(usuario)
            mostrar_exito(f"Bienvenido(a), {usuario.nombre} ({usuario.rol()}).")
        return opcion

    def _ingresar_al_menu(self) -> bool:
        """Abre el menú del perfil autenticado. Devuelve True si se pidió salir."""
        usuario = self._sesion.usuario_actual
        if usuario is None:
            return False
        if isinstance(usuario, Administrador):
            menu = MenuAdmin(self._gestor_usuarios, self._gestor_contrapartes)
        else:
            menu = MenuTrader(
                self._gestor_operaciones,
                self._gestor_plantillas,
                self._gestor_contrapartes,
                gestor_mercado=self._gestor_mercado,
                fabrica=self._fabrica,
            )
        salir = menu.mostrar()
        self._sesion.cerrar()
        return salir

    def pantalla_cambio_contrasena(self) -> None:
        """Pantalla de cambio de contraseña (HU-17).

        =============================================================
            CAMBIO DE CONTRASEÑA
        =============================================================

        Ingrese los datos:

          DNI                        : 74125836
          Contraseña actual          : ********
          Nueva contraseña           : ********
          Confirmar nueva contraseña : ********

        -------------------------------------------------------------
        ¿Desea cambiar la contraseña? (S/N): _
        """
        encabezado("CAMBIO DE CONTRASEÑA")
        print("\nIngrese los datos:\n")
        dni = leer_dato("DNI                       ", validar_dni)
        actual = leer_contrasena("Contraseña actual         ")
        nueva = leer_contrasena("Nueva contraseña          ")
        confirmacion = leer_contrasena("Confirmar nueva contraseña")
        print(SUBRAYADO)
        if not confirmar("¿Desea cambiar la contraseña?"):
            print("  Operación cancelada.")
            return
        try:
            self._gestor_usuarios.cambiar_contrasena_por_dni(dni, actual, nueva, confirmacion)
            mostrar_exito("Contraseña actualizada correctamente.")
        except ErrorSimulador as error:
            mostrar_error(error)
