# Casio Robotics Toolbox

[Español](README.md) · [Documentation](docs/EN)

[![Tests]([https://github.com/leonardo-gaspar-mejia/Robotics_Toolbox_Casio/actions/workflows/tests.yml/badge.svg)](https://github.com/leonardo-gaspar-mejia/Robotics_Toolbox_Casio/actions/workflows/tests.yml](https://github.com/leonardo-gaspar-mejia/Robotics_kinematics/tree/master/tests))

**A lightweight mathematics and robotics toolbox for the Casio fx-CG50:** matrix operations, symbolic computation, spatial transformations, and robotic manipulator kinematics running in the calculator's Python environment.

| Information | Details |
|---|---|
| Version | 1.2 |
| Platform | Casio fx-CG50 (Python based on MicroPython 1.9.4) |
| Tested on hardware | Symbolic forward kinematics: Stanford (6 DOF) and 2R/3R serial chains |
| Tests | 68 on PC using pytest · 24 for the calculator in `testInCasio/` |

> Passing tests on a PC do not demonstrate that a function works on the calculator. Compatibility with other calculator models or Python implementations is not guaranteed.

## Demonstration: Stanford Robot (6 DOF)

The [`casio/ejemplo_stanford.py`](casio/ejemplo_stanford.py) script defines the Denavit–Hartenberg (DH) parameter table and symbolically calculates the forward homogeneous transformation `T06` on a Casio fx-CG50.

| i | θ | d | a | α |
|---|---|---|---|---|
| 1 | θ1 | 0 | 0 | −π/2 |
| 2 | θ2 | d2 | 0 | π/2 |
| 3 | 0 | d3 | 0 | 0 |
| 4 | θ4 | d4 | 0 | −π/2 |
| 5 | θ5 | 0 | 0 | π/2 |
| 6 | θ6 | d6 | 0 | 0 |

Joint variables: θ1, θ2, d3, θ4, θ5, and θ6. The distances d2, d4, and d6 are fixed geometric parameters and are retained as symbolic constants.

With all angular variables set to zero, the end-effector position is `x = 0`, `y = d2`, and `z = d3 + d4 + d6`.

### Running the example

1. Copy the modules from `casio/` to the calculator, including `ejemplo_stanford.py`, and keep them together.
2. Run `ejemplo_stanford.py` from the calculator's Python mode.

No `pip` installation or external libraries are required.

## Basic example

```python
from syms import Syms, grados
from rot import Des

# Symbolic rotation around the Z axis
theta = Syms("theta")
Des.rotz3(theta).mostrar()

# DH transformation: (theta, d, a, alpha), in radians
Des.DH(grados(45), 0, 2, 0).mostrar()
```

## Features

- **Symbolic engine:** variables, sine, cosine, powers, substitution, and simplification.
- **Matrices:** basic operations, transposition, and determinant calculation using cofactor expansion (computationally expensive for large matrices).
- **Transformations:** rotations, translations, RPY, axis-angle representations, and homogeneous transformation inversion.
- **Kinematics:** DH matrices and DH table composition for manipulators with up to 6 DOF.
- **Jacobian:** symbolic differentiation of supported expressions.
- **Display formatting:** full or compact expression formatting adapted to the calculator's screen.

For scalar multiplication on the calculator, using `producto()` is recommended instead of the `*` operator.

Parameter ordering and conventions follow the reference toolbox used by Dr. César Chávez.

## Limitations

- This is not a general-purpose computer algebra system.
- It does not include an inverse kinematics solver.
- The symbolic differentiator does not support powers with symbolic exponents.

For more information, see the [documentation](docs/SPA-ES/), the [changelog](CHANGELOG.md), and the [license](LICENSE).

## PC Tests

```bash
python -m pip install -r requirements-dev.txt
python -m pytest
```

## Related project

For 3D visualization on a PC, see [SimpleRobotics](https://pypi.org/project/simplerobotics/), another library developed by me based on Dr. César A. Chávez-Olivares's MATLAB robotics toolbox. It uses a different API.
