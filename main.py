"""Punto de entrada del Simulador Forward y NDF.

Responsable: Cristopher.

Inicializa los gestores y arranca el menú de inicio de sesión.
"""

from gestores import (
    GestorContrapartes,
    GestorOperaciones,
    GestorPlantillas,
    GestorUsuarios,
)
from menus import MenuLogin


def main() -> None:
    """Inicializa el sistema y ejecuta el menú de inicio de sesión."""
    gestor_usuarios = GestorUsuarios()
    gestor_contrapartes = GestorContrapartes()
    gestor_operaciones = GestorOperaciones()
    gestor_plantillas = GestorPlantillas()

    # TODO (Cristopher): crear el usuario administrador inicial y datos de prueba.

    menu = MenuLogin(
        gestor_usuarios=gestor_usuarios,
        gestor_contrapartes=gestor_contrapartes,
        gestor_operaciones=gestor_operaciones,
        gestor_plantillas=gestor_plantillas,
    )
    menu.iniciar()


if __name__ == "__main__":
    main()
