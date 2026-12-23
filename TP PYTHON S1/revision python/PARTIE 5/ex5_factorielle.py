n = int(input("Entier positif n : "))
if n < 0:
    print("n doit être positif")
else:
    f = 1
    for i in range(1, n + 1):
        f = f * i
    print("Factorielle :", f)
