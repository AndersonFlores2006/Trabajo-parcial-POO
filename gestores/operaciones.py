"Gestión de operaciones."

from modelos.operaciones import Forward, NDF, Operacion
from servicios.validaciones import DatoInvalidoError, NoEncontradoError, validar_texto


class GestorOperaciones:

    def __init__(self) -> None:
        self._operaciones: list[Operacion] = []

    def registrar(self, operacion: Operacion) -> None:
        if not isinstance(operacion, Operacion):
            raise TypeError("Solo se pueden registrar objetos Operacion.")
        if any(actual.id_operacion == operacion.id_operacion for actual in self._operaciones):
            raise DatoInvalidoError("Ya existe una operacion con ese ID.")
        self._operaciones.append(operacion)

    def listar(self) -> list[Operacion]:
        return list(self._operaciones)

    def buscar(self, id_operacion: str) -> Operacion:
        codigo = validar_texto(id_operacion, "ID de operacion").upper()
        for operacion in self._operaciones:
            if operacion.id_operacion.upper() == codigo:
                return operacion
        raise NoEncontradoError("No se encontro una operacion con ese ID.")

    def comparar(self, id_uno: str, id_dos: str) -> str:
        primera = self.buscar(id_uno)
        segunda = self.buscar(id_dos)

        filas = [
            ("Tipo", primera.tipo, segunda.tipo),
            ("Monto USD", f"{primera.monto:,.2f}", f"{segunda.monto:,.2f}"),
            ("TC pactado", f"{primera.tc_pactado:.4f}", f"{segunda.tc_pactado:.4f}"),
            (
                "TC referencia/fixing",
                self._referencia(primera),
                self._referencia(segunda),
            ),
            (
                "Resultado / Diferencia",
                self._resultado(primera),
                self._resultado(segunda),
            ),
            ("Modalidad", self._modalidad(primera), self._modalidad(segunda)),
        ]

        # El ancho de cada columna se calcula con el texto mas largo que contiene.
        ancho_concepto = max(len("CONCEPTO"), *(len(fila[0]) for fila in filas)) + 3
        ancho_uno = max(len("OPERACION 1"), len(primera.id_operacion), *(len(fila[1]) for fila in filas)) + 3
        ancho_dos = max(len("OPERACION 2"), len(segunda.id_operacion), *(len(fila[2]) for fila in filas)) + 3

        def linea(concepto: str, valor_uno: str, valor_dos: str) -> str:
            return f"  {concepto:<{ancho_concepto}}{valor_uno:<{ancho_uno}}{valor_dos:<{ancho_dos}}".rstrip()

        lineas = [
            linea("CONCEPTO", "OPERACION 1", "OPERACION 2"),
            linea("", primera.id_operacion, segunda.id_operacion),
            linea("-" * (ancho_concepto - 2), "-" * (ancho_uno - 2), "-" * (ancho_dos - 2)),
        ]
        for concepto, valor_uno, valor_dos in filas:
            lineas.append(linea(concepto, valor_uno, valor_dos))
        return "\n".join(lineas)

    @staticmethod
    def _referencia(operacion: Operacion) -> str:
        if isinstance(operacion, Forward) and operacion.mercado is not None:
            return f"{operacion.mercado.spot:.4f}"
        if isinstance(operacion, NDF):
            return f"{operacion.tc_fixing:.4f}"
        return "N/D"

    @staticmethod
    def _resultado(operacion: Operacion) -> str:
        try:
            return f"{operacion.calcular_resultado():,.2f} PEN"
        except (ValueError, NotImplementedError):
            return "N/D"

    @staticmethod
    def _modalidad(operacion: Operacion) -> str:
        if isinstance(operacion, Forward):
            return "Con entrega" if operacion.con_entrega else "Sin entrega"
        if isinstance(operacion, NDF):
            return "Por diferencias"
        return "N/D"