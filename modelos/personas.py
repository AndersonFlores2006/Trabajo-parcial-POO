"Clases de personas del sistema."

from abc import ABC, abstractmethod

from servicios.validaciones import (
    CredencialesInvalidasError,
    validar_contrasena,
    validar_texto,
)


class Usuario(ABC):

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
        raise NotImplementedError

    def verificar_contrasena(self, contrasena: str) -> bool:
        return self._contrasena == contrasena

    def cambiar_contrasena(self, actual: str, nueva: str, confirmacion: str) -> None:
        if not self.verificar_contrasena(actual):
            raise CredencialesInvalidasError("La contrasena actual no es correcta.")
        self._contrasena = validar_contrasena(nueva, confirmacion)

    def mostrar_datos(self) -> str:
        return f"DNI: {self._dni} | Nombre: {self._nombre} | Rol: {self.rol()}"

    def __str__(self) -> str:
        return self.mostrar_datos()


class Administrador(Usuario):

    def rol(self) -> str:
        return "administrador"


class Trader(Usuario):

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
        return (
            f"Nombre: {self._nombre} | Tipo: {self._tipo} | "
            f"RUC: {self._ruc} | Contacto: {self._contacto}"
        )

    def __str__(self) -> str:
        return self.mostrar_datos()
