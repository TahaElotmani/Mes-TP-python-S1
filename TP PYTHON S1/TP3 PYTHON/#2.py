#Puissance par multiplications successives
#2.py
n = int(input("Entrez un nombre entier  : "))
p = int(input("Entrez la puissance : "))
result = 1
for i in range(p):
    result = result * n
print("La puissance de", n, "par", p, "est :", result)
