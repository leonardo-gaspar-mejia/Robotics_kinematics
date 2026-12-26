# Casio Robotics Toolbox

[English](README_EN.md) · [Documentación](docs/SPA-ES)

[![Tests]([https://github.com/leonardo-gaspar-mejia/Robotics_Toolbox_Casio/actions/workflows/tests.yml/badge.svg)](https://github.com/leonardo-gaspar-mejia/Robotics_Toolbox_Casio/actions/workflows/tests.yml](https://github.com/leonardo-gaspar-mejia/Robotics_kinematics/tree/master/tests))

**Toolbox ligera de matemáticas y robótica para la Casio fx-CG50:** matrices, cálculo simbólico, transformaciones espaciales y cinemática de manipuladores en el Python de la calculadora.

| Información | Detalle |
|---|---|
| Versión | 1.2 |
| Plataforma | Casio fx-CG50 (Python basado en MicroPython 1.9.4) |
| Probado en hardware | Cinemática directa simbólica: Stanford (6 GDL) y cadenas 2R/3R |
| Pruebas | 68 en PC con pytest · 24 para la calculadora en `testInCasio/` |

> Las pruebas en PC no demuestran que una función trabaje en cualquier calculadora. No se garantiza compatibilidad con otros modelos o implementaciones.

## Demostración: robot Stanford (6 GDL)

El script [`casio/ejemplo_stanford.py`](casio/ejemplo_stanford.py) construye la tabla de Denavit-Hartenberg (DH) y calcula en forma simbólica la transformación directa `T06` en una fx-CG50.

| i | θ | d | a | α |
|---|---|---|---|---|
| 1 | θ1 | 0 | 0 | −π/2 |
| 2 | θ2 | d2 | 0 | π/2 |
| 3 | 0 | d3 | 0 | 0 |
| 4 | θ4 | d4 | 0 | −π/2 |
| 5 | θ5 | 0 | 0 | π/2 |
| 6 | θ6 | d6 | 0 | 0 |

Variables articulares: θ1, θ2, d3, θ4, θ5 y θ6. Las distancias d2, d4 y d6 son fijas y se conservan como símbolos.

Con todos los ángulos en cero, la posición del efector es `x = 0`, `y = d2`, `z = d3 + d4 + d6`.


### Ejecutarlo

1. Copia a la calculadora los módulos de `casio/`, incluido `ejemplo_stanford.py`, y mantenlos juntos.
2. Ejecuta `ejemplo_stanford.py` desde el modo Python.

No necesita `pip` ni bibliotecas externas.

## Ejemplo básico

```python
from syms import Syms, grados
from rot import Des

# Rotación simbólica alrededor de Z
theta = Syms("theta")
Des.rotz3(theta).mostrar()

# Transformación DH: (theta, d, a, alpha), en radianes
Des.DH(grados(45), 0, 2, 0).mostrar()
```

## Funcionalidades

- **Motor simbólico:** variables, seno, coseno, potencias, sustitución y simplificación.
- **Matrices:** operaciones básicas, transpuesta y determinante por cofactores (costoso en matrices grandes).
- **Transformaciones:** rotaciones, traslaciones, RPY, eje-ángulo e inversa homogénea.
- **Cinemática:** matrices DH y composición de tablas de hasta 6 GDL.
- **Jacobiano:** derivación simbólica de las expresiones admitidas.
- **Presentación:** formato completo o compacto para la pantalla.

Para multiplicar por escalares en la calculadora se recomienda `producto()` en lugar del operador `*`.

El orden de parámetros y las convenciones siguen la toolbox de referencia del Dr. César Chávez.

## Limitaciones

- No es un sistema de álgebra simbólica general.
- No incluye un solucionador de cinemática inversa.
- El derivador no admite potencias con exponente simbólico.

Más información en la [documentación](docs/SPA-ES/), el [historial de cambios](CHANGELOG.md) y la [licencia](LICENSE).

## Pruebas en PC

```bash
python -m pip install -r requirements-dev.txt
python -m pytest
```

## Proyecto relacionado

Para visualización 3D en PC, consulta [SimpleRobotics](https://pypi.org/project/simplerobotics/), otra biblioteca mía basada en la toolbox de MATLAB del Dr. César A. Chávez-Olivares. Usa una API distinta.
