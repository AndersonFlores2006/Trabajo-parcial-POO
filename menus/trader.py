"""Pantallas del perfil trader.

Responsable: Enzo.
"""

from gestores import GestorContrapartes, GestorOperaciones, GestorPlantillas


class MenuTrader:
    """Menú y pantallas del trader."""

    def __init__(
        self,
        gestor_operaciones: GestorOperaciones,
        gestor_plantillas: GestorPlantillas,
        gestor_contrapartes: GestorContrapartes,
    ) -> None:
        self._gestor_operaciones = gestor_operaciones
        self._gestor_plantillas = gestor_plantillas
        self._gestor_contrapartes = gestor_contrapartes

    def mostrar(self) -> None:
        """Bucle del menú del trader.

        =============================================================
            Mesa de Trading – Dólares USD/PEN
        =============================================================

          [1] Registrar operación Forward
          [2] Registrar operación NDF
          [3] Listar operaciones registradas
          [4] Buscar operación por ID
          [5] Comparar operaciones
          [6] Crear plantilla de simulación
          [7] Aplicar plantilla a nueva operación
          [0] Salir

        =============================================================
        Seleccione una opción: _
        """
        # TODO (Enzo): implementar el bucle y llamar a cada pantalla.
        raise NotImplementedError

    def pantalla_registrar_forward(self) -> None:
        """Registro de operación Forward (HU-01, HU-03, HU-04, HU-05, HU-13)."""
        # TODO (Enzo): pedir contraparte, monto, spot, fechas y puntos;
        # mostrar tipo de cambio forward (spot + puntos) y resultado estimado.
        raise NotImplementedError

    def pantalla_registrar_ndf(self) -> None:
        """Registro de operación NDF (HU-02, HU-03, HU-04, HU-13)."""
        # TODO (Enzo): igual que Forward, agregando fecha y tipo de cambio fixing.
        raise NotImplementedError

    def pantalla_listar_operaciones(self) -> None:
        """Listado de operaciones (HU-09)."""
        # TODO (Enzo): mostrar tabla con ID, tipo, cliente, monto, TC y fechas.
        raise NotImplementedError

    def pantalla_buscar_operacion(self) -> None:
        """Búsqueda por ID (HU-10)."""
        # TODO (Enzo): pedir ID y mostrar el detalle o avisar que no existe.
        raise NotImplementedError

    def pantalla_comparar_operaciones(self) -> None:
        """Comparación de dos operaciones (HU-11)."""
        # TODO (Enzo): pedir dos IDs y mostrar la comparación lado a lado.
        raise NotImplementedError

    def pantalla_crear_plantilla(self) -> None:
        """Creación de plantilla (HU-12)."""
        # TODO (Enzo): pedir nombre, contraparte, par, TC, fecha y tipo de operación.
        raise NotImplementedError

    def pantalla_aplicar_plantilla(self) -> None:
        """Aplicación de plantilla (HU-13)."""
        # TODO (Enzo): listar plantillas, cargar sus datos y completar la operación.
        raise NotImplementedError
