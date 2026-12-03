"""Excepciones y validación de datos.

Responsable: Sergio.

Concentra el control de errores del sistema para que ninguna entrada
incorrecta interrumpa el programa (HU-14).
"""


class ErrorSimulador(Exception):
    """Excepción base del sistema."""


class DatoInvalidoError(ErrorSimulador):
    """El dato ingresado no cumple el formato o el rango permitido."""


class CredencialesInvalidasError(ErrorSimulador):
    """El DNI o la contraseña no son correctos."""


class NoEncontradoError(ErrorSimulador):
    """No se encontró el registro solicitado."""


def validar_texto(valor: str, campo: str) -> str:
    """Valida que el texto no esté vacío."""
    # TODO (Sergio): implementar.
    raise NotImplementedError


def validar_dni(dni: str) -> str:
    """Valida que el DNI tenga 8 dígitos."""
    # TODO (Sergio): implementar.
    raise NotImplementedError


def validar_ruc(ruc: str) -> str:
    """Valida que el RUC tenga 11 dígitos."""
    # TODO (Sergio): implementar.
    raise NotImplementedError


def validar_monto(monto: float) -> float:
    """Valida que el monto sea mayor a cero."""
    # TODO (Sergio): implementar.
    raise NotImplementedError


def validar_tipo_cambio(tc: float) -> float:
    """Valida que el tipo de cambio sea mayor a cero."""
    # TODO (Sergio): implementar.
    raise NotImplementedError


def validar_tasa(tasa: float) -> float:
    """Valida que la tasa esté en el rango 0–1 (decimal)."""
    # TODO (Sergio): implementar.
    raise NotImplementedError


def validar_fecha(fecha: str) -> str:
    """Valida el formato de fecha dd/mm/aaaa."""
    # TODO (Sergio): implementar.
    raise NotImplementedError
