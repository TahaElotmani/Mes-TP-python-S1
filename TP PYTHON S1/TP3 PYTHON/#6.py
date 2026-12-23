#Inverser une chaîne
ch = input("Entrez une chaîne de caractères : ")
inv = ""
for car in ch :
    inv = car + inv
print("La chaîne inversée est :", inv)