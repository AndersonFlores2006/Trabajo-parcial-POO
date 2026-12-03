"""Gestión de contrapartes.

Responsable: Enzo.
"""

from modelos.personas import Contraparte


class GestorContrapartes:
    """Registro y consulta de contrapartes."""

    def __init__(self) -> None:
        self._contrapartes: list[Contraparte] = []

    def registrar(self, nombre: str, tipo: str, ruc: str, contacto: str) -> Contraparte:
        """Registra una contraparte (HU-08)."""
        # TODO (Enzo): validar y agregar.
        raise NotImplementedError

    def buscar_por_ruc(self, ruc: str) -> Contraparte:
        """Busca una contraparte por RUC (HU-15)."""
        # TODO (Enzo): implementar.
        raise NotImplementedError
