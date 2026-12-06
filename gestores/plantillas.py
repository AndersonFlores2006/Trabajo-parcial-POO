"Gestión de plantillas de simulación."

from modelos.plantillas import Plantilla

from servicios.validaciones import DatoInvalidoError, NoEncontradoError, validar_texto

class GestorPlantillas:
    "Creacion y aplicacion de plantillas reutilizables."

    def __init__(self) -> None:
        self._plantillas: list[Plantilla] = []

    def crear(self, plantilla: Plantilla) -> None:
        if any(actual.nombre.lower() == plantilla.nombre.lower() for actual in self._plantillas):
            raise DatoInvalidoError("Ya existe una plantilla con ese nombre.")
        if not plantilla.codigo:
            plantilla.codigo = self._siguiente_codigo()
        if any(actual.codigo == plantilla.codigo for actual in self._plantillas):
            raise DatoInvalidoError("Ya existe una plantilla con ese codigo.")
        self._plantillas.append(plantilla)

    def listar(self) -> list[Plantilla]:
        return list(self._plantillas)

    def buscar(self, nombre: str) -> Plantilla:
        texto = validar_texto(nombre, "nombre de plantilla").lower()
        for plantilla in self._plantillas:
            if plantilla.nombre.lower() == texto or plantilla.codigo.lower() == texto:
                return plantilla
        raise NoEncontradoError("No se encontro una plantilla con ese nombre.")

    def buscar_por_codigo(self, codigo: str) -> Plantilla:
        texto = validar_texto(codigo, "codigo de plantilla").upper()
        for plantilla in self._plantillas:
            if plantilla.codigo.upper() == texto:
                return plantilla
        raise NoEncontradoError("No se encontro una plantilla con ese codigo.")

    def _siguiente_codigo(self) -> str:
        maximo = 0
        for plantilla in self._plantillas:
            if plantilla.codigo.upper().startswith("PLT-"):
                try:
                    numero = int(plantilla.codigo.split("-", 1)[1])
                except (IndexError, ValueError):
                    continue
                maximo = max(maximo, numero)
        return f"PLT-{maximo + 1:03d}"

