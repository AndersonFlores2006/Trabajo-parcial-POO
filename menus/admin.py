"Pantallas del perfil administrador."

from gestores import GestorContrapartes, GestorUsuarios
from menus.comunes import (
    SUBRAYADO,
    confirmar,
    encabezado,
    leer_contrasena,
    leer_dni,
    leer_opcion,
    leer_ruc,
    leer_texto,
    limpiar_pantalla,
    mostrar_error,
    pausa,
)
from servicios.validaciones import ErrorSimulador


class MenuAdmin:

    def __init__(
        self,
        gestor_usuarios: GestorUsuarios,
        gestor_contrapartes: GestorContrapartes,
    ) -> None:
        self._gestor_usuarios = gestor_usuarios
        self._gestor_contrapartes = gestor_contrapartes

    def mostrar(self) -> str:
        while True:
            limpiar_pantalla()
            encabezado("Administracion Interna")
            print("\n  [1] Creacion de Contraparte")
            print("  [2] Creacion de Trader")
            print("  [3] Consultar Contraparte")
            print("  [4] Consultar Trader")
            print("  [5] Cerrar sesion")
            print("  [0] Salir")
            print(f"\n{SUBRAYADO}")
            opcion = leer_opcion("Seleccione una opcion: ", ["1", "2", "3", "4", "5", "0"])

            try:
                if opcion == "1":
                    self.pantalla_registrar_contraparte()
                elif opcion == "2":
                    self.pantalla_registrar_trader()
                elif opcion == "3":
                    self.pantalla_consultar_contraparte()
                elif opcion == "4":
                    self.pantalla_consultar_trader()
                elif opcion == "5":
                    return "cerrar"
                elif opcion == "0":
                    return "salir"
            except ErrorSimulador as error:
                mostrar_error(error)
                pausa()

    def pantalla_registrar_contraparte(self) -> None:
        limpiar_pantalla()
        encabezado("REGISTRAR CONTRAPARTE")
        print("\nIngrese los datos de la contraparte:\n")
        nombre = leer_texto("  Nombre      : ", "nombre")
        tipo = leer_texto("  Tipo        : ", "tipo")
        ruc = leer_ruc("  RUC         : ")
        contacto = leer_texto("  Contacto    : ", "contacto")

        print(f"\n{SUBRAYADO}")
        if not confirmar("Desea guardar la contraparte?"):
            print("\n  Registro cancelado.")
            pausa()
            return

        contraparte = self._gestor_contrapartes.registrar(nombre, tipo, ruc, contacto)
        print(f"\n  Contraparte registrada: {contraparte.nombre} (RUC {contraparte.ruc})")
        pausa()

    def pantalla_registrar_trader(self) -> None:
        limpiar_pantalla()
        encabezado("REGISTRAR TRADER")
        print("\nIngrese los datos:\n")
        dni = leer_dni("  DNI                  : ")
        nombre = leer_texto("  Nombre completo      : ", "nombre completo")
        cargo = leer_texto("  Cargo                : ", "cargo")
        contrasena = leer_contrasena("  Contrasena           : ")
        confirmacion = leer_contrasena("  Confirmar contrasena : ")

        print(f"\n{SUBRAYADO}")
        if not confirmar("Desea guardar el trader?"):
            print("\n  Registro cancelado.")
            pausa()
            return

        trader = self._gestor_usuarios.registrar_trader(
            dni, nombre, cargo, contrasena, confirmacion
        )
        print(f"\n  Trader registrado: {trader.nombre} (DNI {trader.dni})")
        pausa()

    def pantalla_consultar_contraparte(self) -> None:
        limpiar_pantalla()
        encabezado("CONSULTAR CONTRAPARTE")
        ruc = leer_ruc("\nIngrese el RUC de la contraparte: ")
        contraparte = self._gestor_contrapartes.buscar_por_ruc(ruc)

        print(f"\n{SUBRAYADO}")
        print(f"  Nombre      : {contraparte.nombre}")
        print(f"  Tipo        : {contraparte.tipo}")
        print(f"  RUC         : {contraparte.ruc}")
        print(f"  Contacto    : {contraparte.contacto}")
        print(SUBRAYADO)
        pausa("Presione Enter para regresar...")

    def pantalla_consultar_trader(self) -> None:
        limpiar_pantalla()
        encabezado("CONSULTAR TRADER")
        dni = leer_dni("\nIngrese el DNI de trader: ")
        trader = self._gestor_usuarios.buscar_trader(dni)

        print(f"\n{SUBRAYADO}")
        print(f"  DNI             : {trader.dni}")
        print(f"  Nombre completo : {trader.nombre}")
        print(f"  Cargo           : {trader.cargo}")
        print(SUBRAYADO)
        pausa("Presione Enter para regresar...")