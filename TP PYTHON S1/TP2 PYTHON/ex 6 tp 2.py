#exercice 6 : lire 2 entier A ET B puis determiner si a est divisiblke par b
#debut
A = int(input("Entrez un entier A : "))
B = int(input("Entrez un entier B : "))
if A % B == 0:
    print(A, "est divisible par", B)
else :
    print(A, "n'est pas divisible par", B)