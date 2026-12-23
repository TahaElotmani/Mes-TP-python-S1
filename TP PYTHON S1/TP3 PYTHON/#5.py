#Lire un entier N et afficher sa table de multiplication de 1 à 10, sous la forme : N × i = résultat
N = int(input("Entrez un nombre entier : "))
for i in range(1, 11):
    resultat = N * i
    print(f"{N} × {i} = {resultat}")