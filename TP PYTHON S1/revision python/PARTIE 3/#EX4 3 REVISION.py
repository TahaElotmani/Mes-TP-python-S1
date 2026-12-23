N1 = int(input("Entrez le premier nombre entier : "))
N2 = int(input("Entrez le deuxième nombre entier : "))
N3 = int(input("Entrez le troisième nombre entier : "))

if N1 >= N2 and N1 >= N3:
    print(N1, "est le plus grand nombre.")
elif N2 >= N1 and N2 >= N3:
    print(N2, "est le plus grand nombre.")
else:
    print(N3, "est le plus grand nombre.")