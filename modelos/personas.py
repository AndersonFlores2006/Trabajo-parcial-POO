"""Clases de personas del sistema.

Responsable: René.

Contiene la jerarquía de usuarios (herencia y polimorfismo) y la clase
Contraparte.
"""

from abc import ABC, abstractmethod


class Usuario(ABC):
    """Clase base abstracta para los usuarios del sistema."""

    def __init__(self, dni: str, nombre: str, contrasena: str) -> None:
        self._dni = dni
        self._nombre = nombre
        self._contrasena = contrasena

    @property
    def dni(self) -> str:
        return self._dni

    @property
    def nombre(self) -> str:
        return self._nombre

    @abstractmethod
    def rol(self) -> str:
        """Devuelve el rol del usuario ('administrador' o 'trader')."""
        raise NotImplementedError

    def verificar_contrasena(self, contrasena: str) -> bool:
        """Compara la contraseña ingresada con la almacenada."""
        # TODO (René): implementar.
        raise NotImplementedError

    def cambiar_contrasena(self, actual: str, nueva: str, confirmacion: str) -> None:
        """Cambia la contraseña validando la actual y la confirmación."""
        # TODO (René): validar y actualizar.
        raise NotImplementedError

    def mostrar_datos(self) -> str:
        """Devuelve un texto con los datos públicos del usuario (sin contraseña)."""
        # TODO (René): implementar.
        raise NotImplementedError


class Administrador(Usuario):
    """Usuario con permisos de gestión de traders y contrapartes."""

    def rol(self) -> str:
        return "administrador"


class Trader(Usuario):
    """Usuario que prepara y revisa simulaciones Forward y NDF."""

    def __init__(self, dni: str, nombre: str, cargo: str, contrasena: str) -> None:
        super().__init__(dni, nombre, contrasena)
        self._cargo = cargo

    @property
    def cargo(self) -> str:
        return self._cargo

    def rol(self) -> str:
        return "trader"


class Contraparte:
    """Entidad con la que se pactan las operaciones."""

    def __init__(self, nombre: str, tipo: str, ruc: str, contacto: str) -> None:
        self._nombre = nombre
        self._tipo = tipo
        self._ruc = ruc
        self._contacto = contacto

    @property
    def ruc(self) -> str:
        return self._ruc

    def mostrar_datos(self) -> str:
        """Devuelve nombre, tipo, RUC y contacto de la contraparte."""
        # TODO (René): implementar.
        raise NotImplementedError
