ch = input("Chaîne : ")
resultat = ""
compteur = 0
for i in range(len(ch)):
    compteur = compteur + 1
    if i == len(ch) - 1 or ch[i] != ch[i + 1]:
        resultat = resultat + ch[i] + str(compteur)
        compteur = 0
print(resultat)