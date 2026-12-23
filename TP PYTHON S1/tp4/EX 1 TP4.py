n = int(input("Entier positif : "))
somme = 0
for d in range(1, n):
    if n % d == 0:
        somme += d

if n > 0 and somme == n:
    print(n, "est parfait")
else:
    print(n, "n'est pas parfait")