#exercice 1 : lire longeur et largeur d'un rectangle puis determiner si c'est un carre ou un rectangle
#debut
long = float(input("Entrez la longueur du rectangle : "))
large = float(input("Entrez la largeur du rectangle : "))
if long == large:
    print("C'est un carré.")
else : 
    print("C'est un rectangle.")
