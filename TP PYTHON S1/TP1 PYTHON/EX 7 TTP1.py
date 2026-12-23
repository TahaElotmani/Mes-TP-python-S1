a = float(input("a = "))
b = float(input("b = "))
temp = a
a = b
b = temp   # en Python, on peut aussi écrire : a, b = b, a
print("a =", a)
print("b =", b)