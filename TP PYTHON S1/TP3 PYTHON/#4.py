#Lire un entier positif et déterminer s’il est parfait
n = int(input("Entrez un nombre entier positif : "))
S = 0
for i in range(1, n):
    if n % i == 0:
        S += i
if S == n:
    print(n, "est un nombre parfait.")
else:
    print(n, "n'est pas un nombre parfait.")