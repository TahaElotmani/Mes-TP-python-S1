N = int(input("N = "))
for n in range(1, N + 1):
    somme = 0
    for d in range(1, n):
        if n % d == 0:
            somme += d
    if somme == n:
        print(n)