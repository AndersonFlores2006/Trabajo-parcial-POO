"""Gestión de operaciones.

Responsable: Enzo.
"""

from modelos.operaciones import NDF, Forward, Operacion
from servicios.validaciones import DatoInvalidoError, NoEncontradoError


def _referencia(operacion: Operacion) -> str:
    """TC de referencia: forward calculado (Forward) o fixing (NDF)."""
    if isinstance(operacion, Forward):
        return f"{operacion.calcular_tc_forward():.4f} (fwd)"
    if isinstance(operacion, NDF):
        return f"{operacion.tc_fixing:.4f} (fixing)"
    return "-"


def _modalidad(operacion: Operacion) -> str:
    if isinstance(operacion, Forward):
        return "Entrega física" if operacion.con_entrega else "Sin entrega"
    return "Por diferencias"


class GestorOperaciones:
    """Registro, listado, búsqueda y comparación de operaciones."""

    def __init__(self) -> None:
        self._operaciones: list[Operacion] = []

    def registrar(self, operacion: Operacion) -> None:
        """Agrega una operación a la sesión (HU-01, HU-02)."""
        operacion.validar_datos()
        if any(op.id_operacion == operacion.id_operacion for op in self._operaciones):
            raise DatoInvalidoError(f"Ya existe una operación con ID {operacion.id_operacion}.")
        self._operaciones.append(operacion)

    def listar(self) -> list[Operacion]:
        """Devuelve todas las operaciones registradas (HU-09)."""
        return list(self._operaciones)

    def buscar(self, id_operacion: str) -> Operacion:
        """Busca una operación por ID (HU-10)."""
        buscado = str(id_operacion).strip().upper()
        for operacion in self._operaciones:
            if operacion.id_operacion.upper() == buscado:
                return operacion
        raise NoEncontradoError(f"No se encontró la operación {buscado}.")

    def comparar(self, id_uno: str, id_dos: str) -> str:
        """Devuelve una comparación textual de dos operaciones (HU-11)."""
        uno = self.buscar(id_uno)
        dos = self.buscar(id_dos)
        if uno is dos:
            raise DatoInvalidoError("Seleccione dos operaciones distintas.")

        filas = [
            ("ID", uno.id_operacion, dos.id_operacion),
            ("Tipo", uno.tipo, dos.tipo),
            ("Contraparte", uno.contraparte.nombre, dos.contraparte.nombre),
            ("Monto (USD)", f"{uno.monto:,.2f}", f"{dos.monto:,.2f}"),
            ("TC pactado", f"{uno.tc_pactado:.4f}", f"{dos.tc_pactado:.4f}"),
            ("TC referencia", _referencia(uno), _referencia(dos)),
            ("Resultado (PEN)", f"{uno.calcular_resultado():,.2f}", f"{dos.calcular_resultado():,.2f}"),
            ("Vencimiento", uno.fecha_vencimiento, dos.fecha_vencimiento),
            ("Modalidad", _modalidad(uno), _modalidad(dos)),
        ]
        lineas = [f"  {'Campo':<17}{'Operación 1':<21}{'Operación 2':<21}", "  " + "-" * 57]
        lineas += [f"  {campo:<17}{str(a):<21}{str(b):<21}" for campo, a, b in filas]

        diferencia = uno.calcular_resultado() - dos.calcular_resultado()
        if diferencia > 0:
            lineas.append(f"\n  {uno.id_operacion} tiene mejor resultado por {diferencia:,.2f} PEN.")
        elif diferencia < 0:
            lineas.append(f"\n  {dos.id_operacion} tiene mejor resultado por {-diferencia:,.2f} PEN.")
        else:
            lineas.append("\n  Ambas operaciones tienen el mismo resultado.")
        return "\n".join(lineas)
