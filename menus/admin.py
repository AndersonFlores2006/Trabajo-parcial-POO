"""Pantallas del perfil administrador.

Responsable: Enzo.
"""

from gestores import GestorContrapartes, GestorUsuarios


class MenuAdmin:
    """Menú y pantallas de administración."""

    def __init__(
        self,
        gestor_usuarios: GestorUsuarios,
        gestor_contrapartes: GestorContrapartes,
    ) -> None:
        self._gestor_usuarios = gestor_usuarios
        self._gestor_contrapartes = gestor_contrapartes

    def mostrar(self) -> None:
        """Bucle del menú de administración.

        =============================================================
            Administración Interna
        =============================================================

          [1] Creación de Contraparte
          [2] Creación de Trader
          [3] Consultar Contraparte
          [4] Consultar Trader
          [5] Cerrar sesión
          [0] Salir

        =============================================================
        Seleccione una opción: _
        """
        # TODO (Enzo): implementar el bucle y llamar a cada pantalla.
        raise NotImplementedError

    def pantalla_registrar_contraparte(self) -> None:
        """Registro de contraparte (HU-08).

        =============================================================
            REGISTRAR CONTRAPARTE
        =============================================================

        Ingrese los datos de la contraparte:

          Nombre      : BANCO FENIX
          Tipo        : BANCO
          RUC         : 20100130204
          Contacto    : MARIA LOZANO, 987654321

        =============================================================
        ¿Desea guardar la contraparte? (S/N): _
        """
        # TODO (Enzo): pedir datos, validar y llamar a gestor_contrapartes.
        raise NotImplementedError

    def pantalla_registrar_trader(self) -> None:
        """Registro de trader (HU-07).

        =============================================================
            REGISTRAR TRADER
        =============================================================

        Ingrese los datos:

          DNI                  : 74125836
          Nombre completo      : CARLOS RAMOS
          Cargo                : TRADER FX
          Contraseña           : ********
          Confirmar contraseña : ********

        =============================================================
        ¿Desea guardar el trader? (S/N): _
        """
        # TODO (Enzo): pedir datos y llamar a gestor_usuarios.registrar_trader.
        raise NotImplementedError

    def pantalla_consultar_contraparte(self) -> None:
        """Consulta de contraparte por RUC (HU-15).

        =============================================================
            CONSULTAR CONTRAPARTE
        =============================================================

        Ingrese el RUC de la contraparte: 20100130204

        -------------------------------------------------------------
          Nombre      : BANCO FENIX
          Tipo        : BANCO
          RUC         : 20100130204
          Contacto    : MARIA LOZANO, 987654321
        =============================================================
        ¿Desea regresar? (S/N): _
        """
        # TODO (Enzo): pedir RUC y mostrar con gestor_contrapartes.buscar_por_ruc.
        raise NotImplementedError

    def pantalla_consultar_trader(self) -> None:
        """Consulta de trader por DNI (HU-16).

        =============================================================
            CONSULTAR TRADER
        =============================================================

        Ingrese el DNI de trader: 74125836

        -------------------------------------------------------------
          DNI             : 74125836
          Nombre completo : CARLOS RAMOS
          Cargo           : TRADER FX
        =============================================================
        ¿Desea regresar? (S/N): _
        """
        # TODO (Enzo): pedir DNI y mostrar con gestor_usuarios.buscar_trader.
        raise NotImplementedError
