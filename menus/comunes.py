"""Utilidades comunes de las pantallas.

Responsable: Enzo.

Todas las lecturas de teclado pasan por estas funciones: si el dato es
inválido se muestra el mensaje de error y se vuelve a pedir, de modo que una
excepción nunca interrumpe el programa (HU-14).
"""

import getpass
import sys
from collections.abc import Callable
from typing import Any

from servicios.validaciones import DatoInvalidoError, ErrorSimulador

LINEA = "=" * 61
SUBRAYADO = "-" * 61
APP = "Mesa de Trading FWD/NDF – Dólares USD/PEN"


def encabezado(titulo: str) -> None:
    """Imprime el encabezado estándar de una pantalla."""
    print()
    print(LINEA)
    print(f"    {titulo}")
    print(LINEA)


def mostrar_error(error: Exception) -> None:
    """Muestra un mensaje de error claro sin detener el programa."""
    print(f"  [!] {error}")


def mostrar_exito(mensaje: str) -> None:
    print(f"  [OK] {mensaje}")


def pausa() -> None:
    """Espera a que el usuario presione Enter."""
    input("\nPresione Enter para continuar...")


def leer_texto(etiqueta: str, defecto: str | None = None) -> str:
    """Lee un texto; si se presiona Enter y hay valor por defecto, lo devuelve."""
    sufijo = f" [{defecto}]" if defecto not in (None, "") else ""
    valor = input(f"  {etiqueta}{sufijo}: ").strip()
    if not valor and defecto is not None:
        return str(defecto)
    return valor


def leer_dato(
    etiqueta: str,
    validador: Callable[[str], Any],
    defecto: Any | None = None,
) -> Any:
    """Pide un dato hasta que el validador lo acepte (HU-14)."""
    while True:
        valor = leer_texto(etiqueta, None if defecto is None else str(defecto))
        try:
            return validador(valor)
        except (ErrorSimulador, ValueError) as error:
            mostrar_error(error)


def leer_contrasena(etiqueta: str) -> str:
    """Lee una contraseña sin mostrarla en pantalla cuando es posible."""
    if sys.stdin.isatty():
        return getpass.getpass(f"  {etiqueta}: ")
    return input(f"  {etiqueta}: ")


def confirmar(pregunta: str) -> bool:
    """Pregunta S/N hasta recibir una respuesta válida."""
    while True:
        respuesta = input(f"{pregunta} (S/N): ").strip().upper()
        if respuesta in ("S", "SI", "SÍ"):
            return True
        if respuesta in ("N", "NO"):
            return False
        mostrar_error(DatoInvalidoError("Responda S o N."))


def leer_opcion(opciones_validas: list[str]) -> str:
    """Lee una opción de menú hasta que sea una de las permitidas."""
    while True:
        opcion = input("Seleccione una opción: ").strip()
        if opcion in opciones_validas:
            return opcion
        mostrar_error(DatoInvalidoError("Opción no válida, intente nuevamente."))


def formatear_monto(valor: float) -> str:
    return f"{valor:,.2f}"
