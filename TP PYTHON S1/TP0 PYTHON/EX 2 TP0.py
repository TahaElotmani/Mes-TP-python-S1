#exercice 2 : Masse molaire d une sequence d'ADN 
print("Veuillez entrer le nombre de bases azotees A,T,C,G dans la séquence d'ADN : ")
nombre_A = int(input("Nombre de bases A : "))
nombre_T = int(input("Nombre de bases T : "))
nombre_G= int(input("Nombre de bases G : "))
nombre_C= int(input("Nombre de bases C : "))
masse_molaire = (nombre_A * 313) + (nombre_T * 304) + (nombre_G * 289) + (nombre_C * 329)
print("La masse molaire de la séquence d'ADN est de : ", masse_molaire, " g/mol")