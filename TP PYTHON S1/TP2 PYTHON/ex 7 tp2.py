#exercice 7 : lire le nom et l age de 3 personne puis afficher le nom de la personne la plus agee
#debut
nom1 = input("Entrez le nom de la première personne : ")
age1 = int(input("Entrez l'âge de la première personne : "))
nom2 = input("Entrez le nom de la deuxième personne : ")
age2 = int(input("Entrez l'âge de la deuxième personne : "))
nom3 = input("Entrez le nom de la troisième personne : ")
age3 = int(input("Entrez l'âge de la troisième personne : "))
if age1 > age2 and age1 > age3:
    print("La personne la plus âgée est :", nom1)
elif age2 > age1 and age2 > age3:
    print("La personne la plus âgée est :", nom2)
else :
    print("La personne la plus âgée est :", nom3)