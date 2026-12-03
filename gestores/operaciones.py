"""Gestión de operaciones.

Responsable: Enzo.
"""

from modelos.operaciones import Operacion


class GestorOperaciones:
    """Registro, listado, búsqueda y comparación de operaciones."""

    def __init__(self) -> None:
        self._operaciones: list[Operacion] = []

    def registrar(self, operacion: Operacion) -> None:
        """Agrega una operación a la sesión (HU-01, HU-02)."""
        # TODO (Enzo): implementar.
        raise NotImplementedError

    def listar(self) -> list[Operacion]:
        """Devuelve todas las operaciones registradas (HU-09)."""
        # TODO (Enzo): implementar.
        raise NotImplementedError

    def buscar(self, id_operacion: str) -> Operacion:
        """Busca una operación por ID (HU-10)."""
        # TODO (Enzo): implementar.
        raise NotImplementedError

    def comparar(self, id_uno: str, id_dos: str) -> str:
        """Devuelve una comparación textual de dos operaciones (HU-11)."""
        # TODO (Enzo): implementar.
        raise NotImplementedError
