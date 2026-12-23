#exercice 3 : calcul du pourcentage de GC 
#debut
print("Veuillez entrer le nombre de bases azotees A,T,C,G dans la séquence d'ADN : ")
nombre_A = int(input("Nombre de bases A : "))
nombre_T = int(input("Nombre de bases T : "))
nombre_G = int(input("Nombre de bases G : "))
nombre_C = int(input("Nombre de bases C : "))
pourcentage_GC = (nombre_G + nombre_C) / (nombre_A + nombre_T + nombre_G + nombre_C) * 100
print("Le pourcentage de GC dans la séquence d'ADN est de : ", pourcentage_GC, " %")