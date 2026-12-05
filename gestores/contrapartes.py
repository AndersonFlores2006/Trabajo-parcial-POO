"""Gestión de contrapartes.

Responsable: Enzo.
"""

from modelos.personas import Contraparte
from servicios.validaciones import (
    DatoInvalidoError,
    NoEncontradoError,
    validar_ruc,
    validar_texto,
)


class GestorContrapartes:
    """Registro y consulta de contrapartes."""

    def __init__(self) -> None:
        self._contrapartes: list[Contraparte] = []

    def registrar(self, nombre: str, tipo: str, ruc: str, contacto: str) -> Contraparte:
        """Registra una contraparte (HU-08)."""
        ruc = validar_ruc(ruc)
        if any(c.ruc == ruc for c in self._contrapartes):
            raise DatoInvalidoError(f"Ya existe una contraparte con RUC {ruc}.")
        contraparte = Contraparte(
            validar_texto(nombre, "nombre").upper(),
            validar_texto(tipo, "tipo").upper(),
            ruc,
            validar_texto(contacto, "contacto").upper(),
        )
        self._contrapartes.append(contraparte)
        return contraparte

    def buscar_por_ruc(self, ruc: str) -> Contraparte:
        """Busca una contraparte por RUC (HU-15)."""
        ruc = validar_ruc(ruc)
        for contraparte in self._contrapartes:
            if contraparte.ruc == ruc:
                return contraparte
        raise NoEncontradoError(f"No se encontró una contraparte con RUC {ruc}.")

    def listar(self) -> list[Contraparte]:
        return list(self._contrapartes)
