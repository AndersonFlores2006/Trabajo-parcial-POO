"Punto de entrada del Simulador Forward y NDF."

from gestores import (
    GestorContrapartes,
    GestorMercado,
    GestorOperaciones,
    GestorPlantillas,
    GestorUsuarios,
)
from menus import MenuLogin
from modelos.plantillas import Plantilla

def cargar_datos_demo(
    gestor_contrapartes: GestorContrapartes,
    gestor_plantillas: GestorPlantillas,
) -> None:
    contrapartes = [
        ("Empresa ABC S.A.C.", "EXPORTADOR", "20100130204", "MARIA LOPEZ"),
        ("Importadora XYZ E.I.R.L.", "IMPORTADOR", "20512345678", "JOSE PEREZ"),
        ("Constructora SUR S.A.", "CONSTRUCTORA", "20487654321", "ANA TORRES"),
    ]
    for nombre, tipo, ruc, contacto in contrapartes:
        gestor_contrapartes.registrar(nombre, tipo, ruc, contacto)

    plantillas = [
        Plantilla(
            "Forward Empresas Exportadoras",
            gestor_contrapartes.buscar_por_nombre("Empresa ABC S.A.C."),
            "USD/PEN",
            3.7150,
            90,
            "Forward",
        ),
        Plantilla(
            "NDF Importadores",
            gestor_contrapartes.buscar_por_nombre("Importadora XYZ E.I.R.L."),
            "USD/PEN",
            3.7200,
            90,
            "NDF",
        ),
    ]
    for plantilla in plantillas:
        gestor_plantillas.crear(plantilla)

def main() -> None:
    gestor_usuarios = GestorUsuarios()
    gestor_contrapartes = GestorContrapartes()
    gestor_operaciones = GestorOperaciones()
    gestor_plantillas = GestorPlantillas()
    gestor_mercado = GestorMercado()

    cargar_datos_demo(gestor_contrapartes, gestor_plantillas)

    menu = MenuLogin(
        gestor_usuarios=gestor_usuarios,
        gestor_contrapartes=gestor_contrapartes,
        gestor_operaciones=gestor_operaciones,
        gestor_plantillas=gestor_plantillas,
        gestor_mercado=gestor_mercado,
    )
    menu.iniciar()

if __name__ == "__main__":
    main()
