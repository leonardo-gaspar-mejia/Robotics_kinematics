from syms import Syms, grados, n, pi, crear_seno , crear_coseno, producto as pm, suma as sm, simplificar_trigonometrico as st, resta as rt
from rot import Des
from matriz import Matriz as mt
from jacobiano import Jacobiano as j

theta1 = Syms("theta1")
theta2 = Syms("theta2")
theta3 = Syms("theta3")

l1 = Syms("l1")
l2 = Syms("l2")
l3 = Syms("l3")

DH = mt([[grados(20), 0, .35, 0],
         [rt(grados(30),grados(20)), 0, .45, 0]])

T02 = Des.DH_table(DH)
T02_inv = Des.nsad()
T01 = Des.DH(theta1, 0, l1, 0)
T12 = Des.DH(rt(theta2,theta1), 0, l2, 0)
T01_inv=Des.H_inv(T01)
mt.p_m(T01_inv,T02_inv).mostrar()
r = mt([[theta1],[theta2]])

v = mt([
       [T02[0,3]],
       [T02[1,3]]])
J = j(v,r)

J.mostrar()

detJ = mt.determinante(J,True)

print(st(detJ))
