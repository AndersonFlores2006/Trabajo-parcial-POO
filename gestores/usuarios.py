"Gestión de usuarios."

from modelos.personas import Administrador, Trader, Usuario
from servicios.validaciones import (
    CredencialesInvalidasError,
    DatoInvalidoError,
    NoEncontradoError,
    validar_contrasena,
    validar_dni,
    validar_texto,
)

ADMIN_DNI = "70000001"
ADMIN_NOMBRE = "ADMINISTRADOR DEL SISTEMA"
ADMIN_CONTRASENA = "admin123"

TRADER_DNI = "74125836"
TRADER_NOMBRE = "CARLOS RAMOS"
TRADER_CARGO = "TRADER FX"
TRADER_CONTRASENA = "trader123"


class GestorUsuarios:

    def __init__(self) -> None:
        self._usuarios: list[Usuario] = []
        self._usuarios.append(Administrador(ADMIN_DNI, ADMIN_NOMBRE, ADMIN_CONTRASENA))
        self._usuarios.append(Trader(TRADER_DNI, TRADER_NOMBRE, TRADER_CARGO, TRADER_CONTRASENA))

    def autenticar(self, dni: str, contrasena: str) -> Usuario:
        dni_normalizado = str(dni).strip()
        for usuario in self._usuarios:
            if usuario.dni == dni_normalizado and usuario.verificar_contrasena(contrasena):
                return usuario
        raise CredencialesInvalidasError("DNI o contrasena incorrectos.")

    def registrar_trader(
        self, dni: str, nombre: str, cargo: str, contrasena: str, confirmacion: str
    ) -> Trader:
        dni_validado = validar_dni(dni)
        nombre_validado = validar_texto(nombre, "nombre completo")
        cargo_validado = validar_texto(cargo, "cargo")
        contrasena_validada = validar_contrasena(contrasena, confirmacion)

        if any(usuario.dni == dni_validado for usuario in self._usuarios):
            raise DatoInvalidoError("Ya existe un usuario registrado con ese DNI.")

        trader = Trader(dni_validado, nombre_validado, cargo_validado, contrasena_validada)
        self._usuarios.append(trader)
        return trader

    def buscar_trader(self, dni: str) -> Trader:
        dni_validado = validar_dni(dni)
        for usuario in self._usuarios:
            if isinstance(usuario, Trader) and usuario.dni == dni_validado:
                return usuario
        raise NoEncontradoError("No se encontro un trader con ese DNI.")

    def buscar_por_dni(self, dni: str) -> Usuario:
        dni_validado = validar_dni(dni)
        for usuario in self._usuarios:
            if usuario.dni == dni_validado:
                return usuario
        raise NoEncontradoError("No se encontro un usuario con ese DNI.")

    def listar_traders(self) -> list[Trader]:
        return [usuario for usuario in self._usuarios if isinstance(usuario, Trader)]

    def cambiar_contrasena(
        self, usuario: Usuario, actual: str, nueva: str, confirmacion: str
    ) -> None:
        usuario.cambiar_contrasena(actual, nueva, confirmacion)
