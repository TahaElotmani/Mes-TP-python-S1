#Lire une chaîne et construire une nouvelle chaîne dans laquelle toutes les lettres sont en majuscules
ch = input("Entrez une chaîne de caractères : ")
new_ch = ""
for c in ch :
        new_ch += c.upper()
print("La nouvelle chaîne est :", new_ch)