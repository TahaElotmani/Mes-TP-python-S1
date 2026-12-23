
n = int(input("Entier positif : "))
texte = str(n)
puissance = len(texte)
somme = 0
for chiffre in texte:
    somme = somme + int(chiffre) ** puissance
if somme == n:
    print(n, "est un nombre d'Armstrong")
else:
    print(n, "n'est pas un nombre d'Armstrong")
N = int(input("N = "))
print("Nombres d'Armstrong entre 1 et", N, ":")

for n in range(1, N + 1):
    texte = str(n)
    puissance = len(texte)
    somme = 0
    for chiffre in texte:
        somme = somme + int(chiffre) ** puissance
    if somme == n:
        print(n)