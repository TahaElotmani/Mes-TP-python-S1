#resolution equation 2eme degree
#debut
a = float(input("a = "))
b = float(input("b = "))
c = float(input("c = "))

if a == 0:
    if b != 0:
        print("Équation du 1er degré, x =", -c / b)
    elif c == 0:
        print("Tout réel est solution")
    else:
        print("Aucune solution")
else:
    delta = b**2 - 4*a*c
    if delta > 0:
        x1 = (-b - sqrt(delta)) / (2*a)
        x2 = (-b + sqrt(delta)) / (2*a)
        print("Deux solutions :", x1, "et", x2)
    elif delta == 0:
        print("Solution double :", -b / (2*a))
    else:
        print("Aucune solution dans R")