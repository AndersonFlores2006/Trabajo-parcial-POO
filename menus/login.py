"""Pantallas de acceso al sistema.

Responsable: Enzo.
"""

from gestores import (
    GestorContrapartes,
    GestorOperaciones,
    GestorPlantillas,
    GestorUsuarios,
    Sesion,
)


class MenuLogin:
    """Pantallas de inicio de sesión y cambio de contraseña."""

    def __init__(
        self,
        gestor_usuarios: GestorUsuarios,
        gestor_contrapartes: GestorContrapartes,
        gestor_operaciones: GestorOperaciones,
        gestor_plantillas: GestorPlantillas,
    ) -> None:
        self._gestor_usuarios = gestor_usuarios
        self._gestor_contrapartes = gestor_contrapartes
        self._gestor_operaciones = gestor_operaciones
        self._gestor_plantillas = gestor_plantillas
        self._sesion = Sesion.obtener()

    def iniciar(self) -> None:
        """Bucle principal de inicio de sesión (HU-06)."""
        # TODO (Enzo): mostrar pantalla_inicio_sesion() y actuar según la opción.
        raise NotImplementedError

    def pantalla_inicio_sesion(self) -> None:
        """Pantalla de inicio de sesión.

        =============================================================
            Mesa de Trading FWD/NDF – Dólares USD/PEN
        =============================================================
                    INICIO DE SESIÓN

        Ingrese sus credenciales:

          DNI        : 74125836
          Contraseña : ********

        -------------------------------------------------------------
        ¿Qué acción desea aplicar?

        1. Ingresar
        2. Cerrar
        3. Cambiar contraseña
        """
        # TODO (Enzo): imprimir la pantalla y leer DNI, contraseña y opción.
        raise NotImplementedError

    def pantalla_cambio_contrasena(self) -> None:
        """Pantalla de cambio de contraseña (HU-17).

        =============================================================
            CAMBIO DE CONTRASEÑA
        =============================================================

        Ingrese los datos:

          DNI                        : 74125836
          Contraseña actual          : ********
          Nueva contraseña           : ********
          Confirmar nueva contraseña : ********

        -------------------------------------------------------------
        ¿Desea cambiar la contraseña? (S/N): _
        """
        # TODO (Enzo): pedir datos, validar y llamar a gestor_usuarios.
        raise NotImplementedError
