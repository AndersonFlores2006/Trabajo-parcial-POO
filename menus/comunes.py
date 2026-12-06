"Utilidades comunes de las pantallas."

import getpass

from servicios.validaciones import (
    DatoInvalidoError,
    validar_dni,
    validar_entero_positivo,
    validar_fecha,
    validar_monto,
    validar_ruc,
    validar_tasa,
    validar_texto,
    validar_tipo_cambio,
)

LINEA = "=" * 61
SUBRAYADO = "-" * 61
APP = "Mesa de Trading FWD/NDF - Dolares USD/PEN"

def limpiar_pantalla() -> None:
    print("\033[2J\033[H", end="", flush=True)

def encabezado(titulo: str) -> None:
    print(LINEA)
    for linea in titulo.splitlines():
        print(f"    {linea}")
    print(LINEA)


def pausa(mensaje: str = "Presione Enter para continuar...") -> None:
    input(f"\n{mensaje}")


def confirmar(mensaje: str) -> bool:
    while True:
        respuesta = input(f"{mensaje} (S/N): ").strip().upper()
        if respuesta == "S":
            return True
        if respuesta == "N":
            return False
        print("  Ingrese S para si o N para no.")


def leer_opcion(mensaje: str, opciones: list[str]) -> str:
    while True:
        opcion = input(f"\n{mensaje}").strip()
        if opcion in opciones:
            return opcion
        print(f"  Opcion invalida. Ingrese una de: {', '.join(opciones)}")


def leer_texto(mensaje: str, campo: str, defecto: str | None = None) -> str:
    while True:
        valor = input(mensaje).strip()
        if not valor and defecto is not None:
            valor = defecto
        try:
            return validar_texto(valor, campo)
        except DatoInvalidoError as error:
            print(f"  {error}")


def leer_dni(mensaje: str, defecto: str | None = None) -> str:
    while True:
        valor = input(mensaje).strip()
        if not valor and defecto is not None:
            valor = defecto
        try:
            return validar_dni(valor)
        except DatoInvalidoError as error:
            print(f"  {error}")


def leer_ruc(mensaje: str, defecto: str | None = None) -> str:
    while True:
        valor = input(mensaje).strip()
        if not valor and defecto is not None:
            valor = defecto
        try:
            return validar_ruc(valor)
        except DatoInvalidoError as error:
            print(f"  {error}")


def leer_monto(mensaje: str, defecto: float | None = None) -> float:
    while True:
        valor = input(mensaje).strip()
        if not valor and defecto is not None:
            valor = str(defecto)
        try:
            return validar_monto(valor)
        except DatoInvalidoError as error:
            print(f"  {error}")


def leer_tipo_cambio(mensaje: str, defecto: float | None = None) -> float:
    while True:
        valor = input(mensaje).strip().replace(",", ".")
        if not valor and defecto is not None:
            valor = str(defecto)
        try:
            return validar_tipo_cambio(valor)
        except DatoInvalidoError as error:
            print(f"  {error}")


def leer_tasa(mensaje: str, defecto: float | None = None) -> float:
    while True:
        valor = input(mensaje).strip().replace("%", "").replace(",", ".")
        if not valor and defecto is not None:
            valor = str(defecto)
        try:
            tasa = float(valor)
            if tasa > 1:
                tasa = tasa / 100
            return validar_tasa(tasa)
        except (ValueError, DatoInvalidoError) as error:
            print(f"  {error}")


def leer_fecha(mensaje: str, defecto: str | None = None) -> str:
    while True:
        valor = input(mensaje).strip()
        if not valor and defecto is not None:
            valor = defecto
        try:
            return validar_fecha(valor)
        except DatoInvalidoError as error:
            print(f"  {error}")


def leer_entero(mensaje: str, campo: str, defecto: int | None = None) -> int:
    while True:
        valor = input(mensaje).strip()
        if not valor and defecto is not None:
            valor = str(defecto)
        try:
            return validar_entero_positivo(valor, campo)
        except DatoInvalidoError as error:
            print(f"  {error}")


def leer_contrasena(mensaje: str = "  Contrasena : ") -> str:
    return getpass.getpass(mensaje)


def mostrar_error(mensaje: object) -> None:
    print(f"\n  ERROR: {mensaje}")