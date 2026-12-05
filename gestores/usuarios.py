"""Gestión de usuarios.

Responsable: Enzo.
"""

from modelos.personas import Administrador, Trader, Usuario
from servicios.validaciones import (
    CredencialesInvalidasError,
    DatoInvalidoError,
    NoEncontradoError,
    validar_contrasena,
    validar_dni,
    validar_texto,
)

# Credenciales del administrador inicial (datos ficticios del prototipo).
DNI_ADMIN_INICIAL = "12345678"
CONTRASENA_ADMIN_INICIAL = "admin123"


class GestorUsuarios:
    """Registro, autenticación y consulta de usuarios."""

    def __init__(self) -> None:
        self._usuarios: list[Usuario] = []
        self._usuarios.append(
            Administrador(DNI_ADMIN_INICIAL, "ADMINISTRADOR GENERAL", CONTRASENA_ADMIN_INICIAL)
        )

    def _buscar_usuario(self, dni: str) -> Usuario | None:
        for usuario in self._usuarios:
            if usuario.dni == dni:
                return usuario
        return None

    def autenticar(self, dni: str, contrasena: str) -> Usuario:
        """Valida credenciales y devuelve el usuario (HU-06)."""
        dni = validar_dni(dni)
        usuario = self._buscar_usuario(dni)
        if usuario is None or not usuario.verificar_contrasena(contrasena):
            raise CredencialesInvalidasError("DNI o contraseña incorrectos.")
        return usuario

    def registrar_trader(
        self, dni: str, nombre: str, cargo: str, contrasena: str, confirmacion: str
    ) -> Trader:
        """Registra un trader (HU-07)."""
        dni = validar_dni(dni)
        if self._buscar_usuario(dni) is not None:
            raise DatoInvalidoError(f"Ya existe un usuario con DNI {dni}.")
        trader = Trader(
            dni,
            validar_texto(nombre, "nombre completo").upper(),
            validar_texto(cargo, "cargo").upper(),
            validar_contrasena(contrasena, confirmacion),
        )
        self._usuarios.append(trader)
        return trader

    def buscar_trader(self, dni: str) -> Trader:
        """Busca un trader por DNI (HU-16)."""
        dni = validar_dni(dni)
        usuario = self._buscar_usuario(dni)
        if not isinstance(usuario, Trader):
            raise NoEncontradoError(f"No se encontró un trader con DNI {dni}.")
        return usuario

    def listar_traders(self) -> list[Trader]:
        return [usuario for usuario in self._usuarios if isinstance(usuario, Trader)]

    def cambiar_contrasena(
        self, usuario: Usuario, actual: str, nueva: str, confirmacion: str
    ) -> None:
        """Cambia la contraseña del usuario (HU-17)."""
        if actual == nueva:
            raise DatoInvalidoError("La nueva contraseña debe ser distinta de la actual.")
        usuario.cambiar_contrasena(actual, nueva, confirmacion)

    def cambiar_contrasena_por_dni(
        self, dni: str, actual: str, nueva: str, confirmacion: str
    ) -> None:
        """Cambia la contraseña identificando al usuario por DNI (pantalla de login)."""
        usuario = self.autenticar(dni, actual)
        self.cambiar_contrasena(usuario, actual, nueva, confirmacion)
