"""Gestión de plantillas de simulación.

Responsable: Enzo.
"""

from modelos.plantillas import Plantilla


class GestorPlantillas:
    """Creación y aplicación de plantillas reutilizables."""

    def __init__(self) -> None:
        self._plantillas: list[Plantilla] = []

    def crear(self, plantilla: Plantilla) -> None:
        """Guarda una plantilla en la sesión (HU-12)."""
        # TODO (Enzo): implementar.
        raise NotImplementedError

    def listar(self) -> list[Plantilla]:
        # TODO (Enzo): implementar.
        raise NotImplementedError

    def buscar(self, nombre: str) -> Plantilla:
        """Devuelve una plantilla por nombre (HU-13)."""
        # TODO (Enzo): implementar.
        raise NotImplementedError
