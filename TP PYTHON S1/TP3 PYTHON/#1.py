#1. Somme d’une série
#debut
n = int(input("Entrez un nombre entier  : "))
s = 0
for i in range(1, n + 1):
    s += 1/i
print("La somme des", n, "premiers entiers naturels est :", s)