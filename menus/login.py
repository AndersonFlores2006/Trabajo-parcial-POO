"Pantallas de acceso al sistema."

from gestores import (
    GestorContrapartes,
    GestorMercado,
    GestorOperaciones,
    GestorPlantillas,
    GestorUsuarios,
    Sesion,
)
from menus.comunes import (
    LINEA,
    SUBRAYADO,
    encabezado,
    leer_contrasena,
    leer_dni,
    leer_opcion,
    limpiar_pantalla,
    mostrar_error,
    pausa,
)
from menus.admin import MenuAdmin
from menus.trader import MenuTrader
from patrones.fabrica import FabricaOperaciones
from servicios.validaciones import ErrorSimulador

class MenuLogin:

    def __init__(
        self,
        gestor_usuarios: GestorUsuarios,
        gestor_contrapartes: GestorContrapartes,
        gestor_operaciones: GestorOperaciones,
        gestor_plantillas: GestorPlantillas,
        gestor_mercado: GestorMercado,
        fabrica: FabricaOperaciones | None = None,
    ) -> None:
        self._gestor_usuarios = gestor_usuarios
        self._gestor_contrapartes = gestor_contrapartes
        self._gestor_operaciones = gestor_operaciones
        self._gestor_plantillas = gestor_plantillas
        self._gestor_mercado = gestor_mercado
        self._fabrica = fabrica if fabrica is not None else FabricaOperaciones()
        self._sesion = Sesion.obtener()

    def iniciar(self) -> None:
        while True:
            self.pantalla_inicio_sesion()
            dni = input("  DNI        : ")
            contrasena = leer_contrasena("  Contrasena : ")

            print(f"\n{SUBRAYADO}")
            print("Que accion desea aplicar?\n")
            print("1. Ingresar")
            print("2. Cerrar")
            print("3. Cambiar contrasena")
            accion = leer_opcion("Seleccione una opcion: ", ["1", "2", "3"])

            if accion == "2":
                print("\n  Hasta luego.")
                return

            if accion == "3":
                self.pantalla_cambio_contrasena()
                pausa()
                continue

            try:
                usuario = self._gestor_usuarios.autenticar(dni, contrasena)
            except ErrorSimulador as error:
                mostrar_error(error)
                pausa()
                continue

            self._sesion.iniciar(usuario)
            try:
                if usuario.rol() == "administrador":
                    menu = MenuAdmin(self._gestor_usuarios, self._gestor_contrapartes)
                else:
                    menu = MenuTrader(
                        self._gestor_operaciones,
                        self._gestor_plantillas,
                        self._gestor_contrapartes,
                        self._gestor_mercado,
                        usuario,
                        self._fabrica,
                    )
                resultado = menu.mostrar()
            finally:
                self._sesion.cerrar()

            if resultado == "salir":
                print("\n  Hasta luego.")
                return

    def pantalla_inicio_sesion(self) -> None:
        limpiar_pantalla()
        encabezado("Mesa de Trading FWD/NDF - Dolares USD/PEN")
        print("\n            INICIO DE SESION\n")
        print("Ingrese sus credenciales:\n")

    def pantalla_cambio_contrasena(self) -> None:
        limpiar_pantalla()
        encabezado("CAMBIO DE CONTRASENA")
        print("\nIngrese los datos:\n")

        dni = leer_dni("  DNI                        : ")
        actual = leer_contrasena("  Contrasena actual          : ")
        nueva = leer_contrasena("  Nueva contrasena           : ")
        confirmacion = leer_contrasena("  Confirmar nueva contrasena : ")

        print(f"\n{SUBRAYADO}")
        respuesta = input("Desea cambiar la contrasena? (S/N): ").strip().upper()
        if respuesta != "S":
            print("\n  Cambio cancelado.")
            return

        try:
            usuario = self._gestor_usuarios.buscar_por_dni(dni)
            self._gestor_usuarios.cambiar_contrasena(usuario, actual, nueva, confirmacion)
        except ErrorSimulador as error:
            mostrar_error(error)
            return

        print("\n  Contrasena actualizada correctamente.")