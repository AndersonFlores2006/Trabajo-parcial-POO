"""Punto de entrada del Simulador Forward y NDF.

Responsable: Cristopher.

Inicializa los gestores, carga datos de prueba y arranca el menú de inicio
de sesión.

Usuarios de prueba (datos ficticios):
    Administrador -> DNI 12345678 / contraseña admin123
    Trader        -> DNI 74125836 / contraseña trader123
"""

import sys

from gestores import (
    GestorContrapartes,
    GestorMercado,
    GestorOperaciones,
    GestorPlantillas,
    GestorUsuarios,
)
from menus import MenuLogin
from modelos.plantillas import Plantilla


def cargar_datos_prueba(
    gestor_usuarios: GestorUsuarios,
    gestor_contrapartes: GestorContrapartes,
    gestor_plantillas: GestorPlantillas,
) -> None:
    """Registra un trader, contrapartes y una plantilla para la demostración."""
    gestor_usuarios.registrar_trader(
        "74125836", "CARLOS RAMOS", "TRADER FX", "trader123", "trader123"
    )
    fenix = gestor_contrapartes.registrar(
        "BANCO FENIX", "BANCO", "20100130204", "MARIA LOZANO, 987654321"
    )
    gestor_contrapartes.registrar(
        "MINERA ANDINA SAC", "CORPORATIVO", "20512345678", "JORGE PAZ, 912345678"
    )
    gestor_plantillas.crear(
        Plantilla("FWD 90 DIAS FENIX", fenix, "USD/PEN", 3.7200, 90, "Forward")
    )


def main() -> None:
    """Inicializa el sistema y ejecuta el menú de inicio de sesión."""
    # Permite mostrar tildes y "ñ" en consolas de Windows.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    gestor_usuarios = GestorUsuarios()  # incluye el administrador inicial
    gestor_contrapartes = GestorContrapartes()
    gestor_operaciones = GestorOperaciones()
    gestor_plantillas = GestorPlantillas()
    gestor_mercado = GestorMercado(spot=3.7100, tasa_local=0.0550, tasa_extranjera=0.0425)

    cargar_datos_prueba(gestor_usuarios, gestor_contrapartes, gestor_plantillas)

    menu = MenuLogin(
        gestor_usuarios=gestor_usuarios,
        gestor_contrapartes=gestor_contrapartes,
        gestor_operaciones=gestor_operaciones,
        gestor_plantillas=gestor_plantillas,
        gestor_mercado=gestor_mercado,
    )
    try:
        menu.iniciar()
    except (KeyboardInterrupt, EOFError):
        print("\n\nPrograma finalizado por el usuario.")


if __name__ == "__main__":
    main()
