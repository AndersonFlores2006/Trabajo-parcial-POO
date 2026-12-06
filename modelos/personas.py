"""Clases de personas del sistema.

Responsable: Rene.

Contiene la jerarquia de usuarios (herencia y polimorfismo) y la clase
Contraparte.
"""

from abc import ABC, abstractmethod

from servicios.validaciones import (
    CredencialesInvalidasError,
    validar_contrasena,
    validar_texto,
)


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
        """Compara la contrasena ingresada con la almacenada."""
        return self._contrasena == contrasena

    def cambiar_contrasena(self, actual: str, nueva: str, confirmacion: str) -> None:
        """Cambia la contrasena validando la actual y la confirmacion."""
        if not self.verificar_contrasena(actual):
            raise CredencialesInvalidasError("La contrasena actual no es correcta.")
        self._contrasena = validar_contrasena(nueva, confirmacion)

    def mostrar_datos(self) -> str:
        """Devuelve un texto con los datos publicos del usuario (sin contrasena)."""
        return f"DNI: {self._dni} | Nombre: {self._nombre} | Rol: {self.rol()}"

    def __str__(self) -> str:
        return self.mostrar_datos()


class Administrador(Usuario):
    """Usuario con permisos de gestion de traders y contrapartes."""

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

    def mostrar_datos(self) -> str:
        return f"DNI: {self._dni} | Nombre: {self._nombre} | Cargo: {self._cargo}"


class Contraparte:
    """Entidad con la que se pactan las operaciones."""

    def __init__(self, nombre: str, tipo: str, ruc: str, contacto: str) -> None:
        self._nombre = nombre
        self._tipo = tipo
        self._ruc = ruc
        self._contacto = contacto

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def tipo(self) -> str:
        return self._tipo

    @property
    def ruc(self) -> str:
        return self._ruc

    @property
    def contacto(self) -> str:
        return self._contacto

    def mostrar_datos(self) -> str:
        """Devuelve nombre, tipo, RUC y contacto de la contraparte."""
        return (
            f"Nombre: {self._nombre} | Tipo: {self._tipo} | "
            f"RUC: {self._ruc} | Contacto: {self._contacto}"
        )

    def __str__(self) -> str:
        return self.mostrar_datos()
