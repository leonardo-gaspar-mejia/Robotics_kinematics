# Robot Stanford (6 GDL), según ejercicio de apuntes de Robótica
# d3: variable prismática; d2, d4 y d6: distancias fijas
from syms import Syms, pi
from rot import Des
from matriz import Matriz

theta1 = Syms("theta1")
theta2 = Syms("theta2")
theta4 = Syms("theta4")
theta5 = Syms("theta5")
theta6 = Syms("theta6")

d2 = Syms("d2")
d3 = Syms("d3")  # articulación prismática
d4 = Syms("d4")
d6 = Syms("d6")

# Columnas: theta, d, a, alpha
DH = Matriz([[theta1, 0, 0, -pi/2],
             [theta2, d2, 0, pi/2],
             [0, d3, 0, 0],
             [theta4, d4, 0, -pi/2],
             [theta5, 0, 0, pi/2],
             [theta6, d6, 0, 0]])

# Cambia el último False a True para ver las transformaciones intermedias y quita o comenta la ultima linea
T06 = Des.DH_table(DH, False, False)
T06.mostrar()