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

    def siguiente_id(self, prefijo: str) -> str:
        prefijo = prefijo.upper()
        maximo = 0
        for operacion in self._operaciones:
            if operacion.id_operacion.upper().startswith(f"{prefijo}-"):
                try:
                    numero = int(operacion.id_operacion.split("-", 1)[1])
                except (IndexError, ValueError):
                    continue
                maximo = max(maximo, numero)
        return f"{prefijo}-{maximo + 1:03d}"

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

        lineas = [
            "  CONCEPTO              OPERACION 1       OPERACION 2",
            f"                        {primera.id_operacion:<17} {segunda.id_operacion:<17}",
            "  ------------------    ------------      ------------",
        ]
        for concepto, valor_uno, valor_dos in filas:
            lineas.append(f"  {concepto:<21} {valor_uno:<17} {valor_dos:<17}")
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

