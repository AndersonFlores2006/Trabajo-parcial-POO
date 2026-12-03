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

## Estructura del proyecto

```
.
├── main.py                 # Punto de entrada
│
├── modelos/                # Clases del sistema
│   ├── personas.py         # Usuario, Administrador, Trader, Contraparte
│   ├── operaciones.py      # Operacion, Forward, NDF, Mercado
│   └── plantillas.py       # Plantilla de simulación
│
├── servicios/              # Lógica de negocio
│   ├── calculos.py         # Fórmulas de forward y NDF
│   └── validaciones.py     # Validaciones y excepciones
│
├── patrones/               # Patrones de diseño
│   └── diseno.py           # Factory Method y Strategy
│
├── gestores/               # Control y almacenamiento
│   ├── sesion.py
│   ├── usuarios.py
│   ├── contrapartes.py
│   ├── operaciones.py
│   └── plantillas.py
│
├── menus/                  # Pantallas de consola
│   ├── comunes.py
│   ├── login.py
│   ├── admin.py
│   └── trader.py
│
└── tests/                  # Pruebas
    ├── test_calculos.py
    └── test_validaciones.py
```

## Qué hizo cada uno

- **Anderson**: la clase `Operacion` y sus hijas `Forward` y `NDF` (herencia y polimorfismo).
- **Sergio**: las fórmulas de cálculo, las validaciones/excepciones y las pruebas.
- **Enzo**: los gestores (sesión, usuarios, contrapartes, operaciones, plantillas) y los menús de consola.
- **René**: las clases de personas y plantillas, y los patrones Factory y Strategy.
- **Cristopher**: el `main.py`, el README y la documentación del informe.

## Pruebas

Desde la raíz del repositorio:

```bash
python -m unittest discover -s tests -v
```

## Ramas de trabajo

Cada integrante crea su rama a partir de `main`:

```bash
git checkout -b anderson
git push -u origin anderson
```

Luego implementa su parte, hace commit y sube los cambios.
