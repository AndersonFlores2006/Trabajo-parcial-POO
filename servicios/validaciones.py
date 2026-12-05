"""Excepciones y validación de datos.

Responsable: Sergio.

Concentra el control de errores del sistema para que ninguna entrada
incorrecta interrumpa el programa (HU-14).
"""

import math
from datetime import datetime


class ErrorSimulador(Exception):
    """Excepción base del sistema."""


class DatoInvalidoError(ErrorSimulador):
    """El dato ingresado no cumple el formato o el rango permitido."""


class CredencialesInvalidasError(ErrorSimulador):
    """El DNI o la contraseña no son correctos."""


class NoEncontradoError(ErrorSimulador):
    """No se encontró el registro solicitado."""


def validar_texto(valor: str, campo: str) -> str:
    """Valida que el texto no esté vacío y lo devuelve sin espacios extremos."""
    if not isinstance(valor, str):
        raise DatoInvalidoError(f"El campo {campo} debe ser texto.")
    texto = valor.strip()
    if not texto:
        raise DatoInvalidoError(f"El campo {campo} no puede estar vacío.")
    return texto


def validar_dni(dni: str) -> str:
    """Valida que el DNI tenga 8 dígitos."""
    texto = str(dni).strip()
    if len(texto) != 8 or not texto.isdigit():
        raise DatoInvalidoError("El DNI debe tener exactamente 8 dígitos.")
    return texto


def validar_ruc(ruc: str) -> str:
    """Valida que el RUC tenga 11 dígitos."""
    texto = str(ruc).strip()
    if len(texto) != 11 or not texto.isdigit():
        raise DatoInvalidoError("El RUC debe tener exactamente 11 dígitos.")
    return texto


def _a_numero(valor, mensaje: str) -> float:
    """Convierte a float aceptando coma decimal; lanza DatoInvalidoError si falla."""
    if isinstance(valor, str):
        valor = valor.strip().replace(",", ".")
    try:
        numero = float(valor)
    except (TypeError, ValueError) as error:
        raise DatoInvalidoError(mensaje) from error
    if not math.isfinite(numero):
        raise DatoInvalidoError(mensaje)
    return numero


def validar_monto(monto: float) -> float:
    """Valida que el monto sea un número mayor a cero."""
    valor = _a_numero(monto, "El monto debe ser un número.")
    if valor <= 0:
        raise DatoInvalidoError("El monto debe ser un número mayor a cero.")
    return valor


def validar_tipo_cambio(tc: float) -> float:
    """Valida que el tipo de cambio sea un número mayor a cero."""
    valor = _a_numero(tc, "El tipo de cambio debe ser un número.")
    if valor <= 0:
        raise DatoInvalidoError("El tipo de cambio debe ser mayor a cero.")
    return valor


def validar_tasa(tasa: float) -> float:
    """Valida que la tasa esté en el rango 0–1 (decimal)."""
    valor = _a_numero(tasa, "La tasa debe ser un número.")
    if valor < 0 or valor > 1:
        raise DatoInvalidoError("La tasa debe estar entre 0% y 100% (en decimal, de 0 a 1).")
    return valor


def validar_fecha(fecha: str) -> str:
    """Valida el formato de fecha dd/mm/aaaa."""
    texto = str(fecha).strip()
    try:
        datetime.strptime(texto, "%d/%m/%Y")
    except (TypeError, ValueError) as error:
        raise DatoInvalidoError("La fecha debe tener el formato dd/mm/aaaa.") from error
    return texto


def validar_rango_fechas(fecha_inicio: str, fecha_fin: str, descripcion: str) -> None:
    """Valida que fecha_fin sea posterior a fecha_inicio."""
    inicio = datetime.strptime(validar_fecha(fecha_inicio), "%d/%m/%Y")
    fin = datetime.strptime(validar_fecha(fecha_fin), "%d/%m/%Y")
    if fin <= inicio:
        raise DatoInvalidoError(f"La {descripcion} debe ser posterior a {fecha_inicio}.")


def validar_entero_positivo(valor: int, campo: str) -> int:
    """Valida que un valor sea un entero mayor a cero."""
    try:
        numero = int(str(valor).strip())
    except (TypeError, ValueError) as error:
        raise DatoInvalidoError(f"El campo {campo} debe ser un número entero.") from error
    if numero <= 0:
        raise DatoInvalidoError(f"El campo {campo} debe ser mayor a cero.")
    return numero


def validar_tipo_operacion(tipo: str) -> str:
    """Valida que el tipo de operación sea Forward o NDF y lo normaliza."""
    texto = str(tipo).strip().lower()
    if texto in ("forward", "fwd", "1"):
        return "forward"
    if texto in ("ndf", "2"):
        return "ndf"
    raise DatoInvalidoError("El tipo de operación debe ser Forward o NDF.")


def validar_contrasena(contrasena: str, confirmacion: str | None = None) -> str:
    """Valida que la contraseña tenga al menos 4 caracteres y coincida con su confirmación."""
    texto = str(contrasena)
    if len(texto.strip()) < 4:
        raise DatoInvalidoError("La contraseña debe tener al menos 4 caracteres.")
    if confirmacion is not None and texto != str(confirmacion):
        raise DatoInvalidoError("Las contraseñas no coinciden.")
    return texto
