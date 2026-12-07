"Excepciones y validacion de datos."

import math
from datetime import datetime

class ErrorSimulador(Exception):
    """Excepcion base del sistema."""


class DatoInvalidoError(ErrorSimulador):
    """El dato ingresado no cumple el formato o el rango permitido."""


class CredencialesInvalidasError(ErrorSimulador):
    """El DNI o la contrasena no son correctos."""


class NoEncontradoError(ErrorSimulador):
    """No se encontro el registro solicitado."""


def validar_texto(valor: str, campo: str) -> str:
    if not isinstance(valor, str):
        raise DatoInvalidoError(f"El campo {campo} debe ser texto.")
    texto = valor.strip()
    if not texto:
        raise DatoInvalidoError(f"El campo {campo} no puede estar vacio.")
    return texto


def validar_dni(dni: str) -> str:
    texto = str(dni).strip()
    if len(texto) != 8 or not texto.isdigit():
        raise DatoInvalidoError("El DNI debe tener exactamente 8 digitos.")
    return texto


def validar_ruc(ruc: str) -> str:
    texto = str(ruc).strip()
    if len(texto) != 11 or not texto.isdigit():
        raise DatoInvalidoError("El RUC debe tener exactamente 11 digitos.")
    return texto


def validar_monto(monto: float) -> float:
    try:
        valor = float(monto)
    except (TypeError, ValueError) as error:
        raise DatoInvalidoError("El monto debe ser un numero.") from error
    if not math.isfinite(valor) or valor <= 0:
        raise DatoInvalidoError("El monto debe ser un numero mayor a cero.")
    return valor


def validar_tipo_cambio(tc: float) -> float:
    try:
        valor = float(tc)
    except (TypeError, ValueError) as error:
        raise DatoInvalidoError("El tipo de cambio debe ser un numero.") from error
    if not math.isfinite(valor) or valor <= 0:
        raise DatoInvalidoError("El tipo de cambio debe ser mayor a cero.")
    return valor


def validar_tasa(tasa: float) -> float:
    try:
        valor = float(tasa)
    except (TypeError, ValueError) as error:
        raise DatoInvalidoError("La tasa debe ser un numero.") from error
    if not math.isfinite(valor) or valor < 0 or valor > 1:
        raise DatoInvalidoError("La tasa debe estar entre 0% y 100%.")
    return valor


def validar_fecha(fecha: str) -> str:
    texto = str(fecha).strip()
    try:
        datetime.strptime(texto, "%d/%m/%Y")
    except (TypeError, ValueError) as error:
        raise DatoInvalidoError("La fecha debe tener el formato dd/mm/aaaa.") from error
    return texto


def validar_entero_positivo(valor: int, campo: str) -> int:
    try:
        numero = int(valor)
    except (TypeError, ValueError) as error:
        raise DatoInvalidoError(f"El campo {campo} debe ser un numero entero.") from error
    if numero < 0:
        raise DatoInvalidoError(f"El campo {campo} no puede ser negativo.")
    return numero


def validar_contrasena(contrasena: str, confirmacion: str | None = None) -> str:
    texto = str(contrasena)
    if len(texto) < 4:
        raise DatoInvalidoError("La contrasena debe tener al menos 4 caracteres.")
    if confirmacion is not None and texto != str(confirmacion):
        raise DatoInvalidoError("Las contrasenas no coinciden.")
    return texto
