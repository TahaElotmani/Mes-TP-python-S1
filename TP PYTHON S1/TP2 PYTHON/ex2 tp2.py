#execice 2 : programme qui demande à l'utilisateur de saisir un nombre entier et qui affiche si ce nombre est pair ou impair
#debut
num = int(input("Entrez un nombre entier : "))
if num % 2 == 0:
    print("Le nombre est pair.")
else :
    print("Le nombre est impair.")