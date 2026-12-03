"""Utilidades comunes de las pantallas.

Responsable: Enzo.
"""

LINEA = "=" * 61
SUBRAYADO = "-" * 61
APP = "Mesa de Trading FWD/NDF – Dólares USD/PEN"


def encabezado(titulo: str) -> None:
    """Imprime el encabezado estándar de una pantalla."""
    print(LINEA)
    print(f"    {titulo}")
    print(LINEA)


def pausa() -> None:
    """Espera a que el usuario presione Enter."""
    # TODO (Enzo): implementar con input().
    raise NotImplementedError
