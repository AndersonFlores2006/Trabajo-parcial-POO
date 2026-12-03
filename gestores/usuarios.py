"""Gestión de usuarios.

Responsable: Enzo.
"""

from modelos.personas import Trader, Usuario


class GestorUsuarios:
    """Registro, autenticación y consulta de usuarios."""

    def __init__(self) -> None:
        self._usuarios: list[Usuario] = []
        # TODO (Enzo): registrar un administrador inicial.

    def autenticar(self, dni: str, contrasena: str) -> Usuario:
        """Valida credenciales y devuelve el usuario (HU-06)."""
        # TODO (Enzo): implementar.
        raise NotImplementedError

    def registrar_trader(
        self, dni: str, nombre: str, cargo: str, contrasena: str, confirmacion: str
    ) -> Trader:
        """Registra un trader (HU-07)."""
        # TODO (Enzo): validar y agregar a la lista.
        raise NotImplementedError

    def buscar_trader(self, dni: str) -> Trader:
        """Busca un trader por DNI (HU-16)."""
        # TODO (Enzo): implementar.
        raise NotImplementedError

    def cambiar_contrasena(
        self, usuario: Usuario, actual: str, nueva: str, confirmacion: str
    ) -> None:
        """Cambia la contraseña del usuario (HU-17)."""
        # TODO (Enzo): implementar.
        raise NotImplementedError
