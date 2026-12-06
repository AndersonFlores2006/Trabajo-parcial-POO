"Gestión de contrapartes."

from modelos.personas import Contraparte
from servicios.validaciones import (
    DatoInvalidoError,
    NoEncontradoError,
    validar_ruc,
    validar_texto,
)

class GestorContrapartes:

    def __init__(self) -> None:
        self._contrapartes: list[Contraparte] = []

    def registrar(self, nombre: str, tipo: str, ruc: str, contacto: str) -> Contraparte:
        nombre_validado = validar_texto(nombre, "nombre")
        tipo_validado = validar_texto(tipo, "tipo")
        ruc_validado = validar_ruc(ruc)
        contacto_validado = validar_texto(contacto, "contacto")

        if any(contraparte.ruc == ruc_validado for contraparte in self._contrapartes):
            raise DatoInvalidoError("Ya existe una contraparte registrada con ese RUC.")

        contraparte = Contraparte(
            nombre_validado,
            tipo_validado,
            ruc_validado,
            contacto_validado,
        )
        self._contrapartes.append(contraparte)
        return contraparte

    def buscar_por_ruc(self, ruc: str) -> Contraparte:
        ruc_validado = validar_ruc(ruc)
        for contraparte in self._contrapartes:
            if contraparte.ruc == ruc_validado:
                return contraparte
        raise NoEncontradoError("No se encontro una contraparte con ese RUC.")

    def buscar_por_nombre(self, nombre: str) -> Contraparte:
        nombre_normalizado = validar_texto(nombre, "nombre del cliente").lower()
        for contraparte in self._contrapartes:
            if contraparte.nombre.lower() == nombre_normalizado:
                return contraparte
        raise NoEncontradoError("No se encontro una contraparte con ese nombre.")

    def obtener_o_crear(self, nombre: str) -> Contraparte:
        try:
            return self.buscar_por_nombre(nombre)
        except NoEncontradoError:
            nombre_validado = validar_texto(nombre, "nombre del cliente")
            numero = len(self._contrapartes) + 1
            ruc_generado = f"2{numero:010d}"[:11]
            return self.registrar(
                nombre_validado,
                "CLIENTE",
                ruc_generado,
                "NO REGISTRADO",
            )

    def listar(self) -> list[Contraparte]:
        return list(self._contrapartes)