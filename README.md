# Simulador Forward y NDF

Programa de consola en Python para simular operaciones Forward y NDF del par
USD/PEN. Es el proyecto del curso **Fundamentos de Programación 2**.

## Cómo ejecutarlo

1. Instala Python 3.10 o superior.
2. Abre una terminal en la raíz del repositorio (donde está `main.py`).
3. Ejecuta:

```bash
python main.py
```

No hace falta instalar librerías adicionales.

## Usuarios de prueba

Los datos viven en memoria y se cargan al iniciar (contrapartes y plantillas de ejemplo incluidas). Las contrapartes solo las registra el administrador; si el trader escribe un cliente que no existe, el sistema lo rechaza y no lo crea.

| Perfil | DNI | Contraseña |
|---|---|---|
| Administrador | `70000001` | `admin123` |
| Trader | `74125836` | `trader123` |

## Cómo ejecutar las pruebas

```bash
python -m unittest discover -s tests -t .
```

Son 79 pruebas: cálculos, validaciones, patrones (fábrica y estrategias), modelos, gestores y el flujo del menú del trader.

## Estructura del proyecto

```
Trabajo-parcial-POO/
├── .gitignore
├── README.md
├── main.py
├── gestores/               # Gestionan las operaciones y los datos del sistema
│   ├── __init__.py
│   ├── contrapartes.py
│   ├── mercado.py
│   ├── operaciones.py
│   ├── plantillas.py
│   ├── sesion.py
│   └── usuarios.py
├── menus/                   # Menús de la interfaz de consola
│   ├── __init__.py
│   ├── admin.py
│   ├── comunes.py
│   ├── login.py
│   └── trader.py
├── modelos/                # Clases que representan los datos del dominio
│   ├── __init__.py
│   ├── operaciones.py
│   ├── personas.py
│   └── plantillas.py
├── patrones/               # Patrones de diseño
│   ├── __init__.py
│   ├── estrategias.py      # Strategy: EstrategiaCalculo, CalculoForward, CalculoNDF
│   └── fabrica.py          # Factory Method: FabricaOperaciones
├── servicios/              # Lógica de negocio reutilizable
│   ├── __init__.py
│   ├── calculos.py
│   └── validaciones.py
└── tests/                  # Pruebas automatizadas
    ├── __init__.py
    ├── test_calculos.py
    ├── test_gestores.py
    ├── test_menu_trader.py
    ├── test_modelos.py
    ├── test_patrones.py
    └── test_validaciones.py
```

## Qué hizo cada uno

- **Anderson**: la clase `Operacion` y sus hijas `Forward` y `NDF` (herencia y polimorfismo).
- **Enzo**: los gestores (sesión, usuarios, contrapartes, operaciones, plantillas), los menús de consola, el `main.py`, el README, la documentación del informe, las fórmulas de cálculo, las validaciones/excepciones y las pruebas.
- **René**: las clases de personas y plantillas, y los patrones Factory y Strategy.

## Patrones de diseño

- **Factory Method** (`patrones/fabrica.py`): `FabricaOperaciones.crear_operacion("forward" | "ndf", ...)` crea la operación y genera su ID (`FWD-001`, `NDF-001`). El menú no conoce las clases concretas.
- **Strategy** (`patrones/estrategias.py`): cada `Operacion` guarda una `EstrategiaCalculo` (`CalculoForward` o `CalculoNDF`) y le delega `calcular_resultado()`. Se puede cambiar con `cambiar_estrategia()`.
- **Prototype** (`Plantilla.clonar()`): al aplicar una plantilla se trabaja sobre una copia.
- **Singleton** (`gestores/sesion.py`): `Sesion` mantiene al usuario autenticado.
