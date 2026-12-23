#Écrire un programme qui demande deux nombres à l'utilisateur et affiche leur somme, différence, produit et quotient  Prévoir le cas où le deuxièmenombre est égal à zéro.

nombre_1 = float(input("Entrez le premier nombre : "))
nombre_2 = float(input("Entrez le deuxième nombre : "))

somme = nombre_1 + nombre_2
différence = nombre_1 - nombre_2
produit = nombre_1 * nombre_2

if nombre_2 != 0:
    quotient = nombre_1 / nombre_2
    print("Le quotient des deux nombres est :", quotient)
else:
    print("Le deuxième nombre est égal à zéro. Le quotient n'est pas défini.")

print("La somme des deux nombres est :", somme)
print("La différence des deux nombres est :", différence)
print("Le produit des deux nombres est :", produit)