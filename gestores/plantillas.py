"""Gestión de plantillas de simulación.

Responsable: Enzo.
"""

from modelos.plantillas import Plantilla
from servicios.validaciones import (
    DatoInvalidoError,
    NoEncontradoError,
    validar_entero_positivo,
    validar_texto,
    validar_tipo_cambio,
    validar_tipo_operacion,
)


class GestorPlantillas:
    """Creación y aplicación de plantillas reutilizables."""

    def __init__(self) -> None:
        self._plantillas: list[Plantilla] = []
        self._contador = 0

    def crear(self, plantilla: Plantilla) -> None:
        """Guarda una plantilla en la sesión (HU-12)."""
        validar_texto(plantilla.nombre, "nombre de la plantilla")
        validar_texto(plantilla.par_moneda, "par de moneda")
        validar_tipo_cambio(plantilla.tc_pactado)
        validar_entero_positivo(plantilla.dias_vencimiento, "días al vencimiento")
        validar_tipo_operacion(plantilla.tipo_operacion)
        if any(p.nombre.upper() == plantilla.nombre.upper() for p in self._plantillas):
            raise DatoInvalidoError(f"Ya existe una plantilla llamada {plantilla.nombre}.")
        self._contador += 1
        plantilla.codigo = f"PLT-{self._contador:03d}"
        self._plantillas.append(plantilla)

    def listar(self) -> list[Plantilla]:
        return list(self._plantillas)

    def buscar(self, nombre: str) -> Plantilla:
        """Devuelve una copia de la plantilla por nombre o código (HU-13).

        Se entrega un clon para que los ajustes de la nueva operación no
        modifiquen la plantilla original.
        """
        buscado = str(nombre).strip().upper()
        for plantilla in self._plantillas:
            if buscado in (plantilla.nombre.upper(), plantilla.codigo.upper()):
                return plantilla.clonar()
        raise NoEncontradoError(f"No se encontró la plantilla {nombre}.")
