#Lire un entier et afficher le nombre de chiffres qui le composent
#debut
n = int(input("Entrez un nombre entier : "))
p = 0
while n != 0:
    n = n // 10
    p += 1
print("Le nombre de chiffres est :", p)
