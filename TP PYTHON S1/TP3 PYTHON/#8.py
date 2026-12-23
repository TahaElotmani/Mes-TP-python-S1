#Lire une chaîne et un caractère, puis compter et afficher le nombre d’occurrences de ce caractère dans la chaîne
ch = input("Entrez une chaîne de caractères : ")
c = input("Entrez un caractère : ")
count = 0
for char in ch:
    if char == c:
        count += 1
print("Le caractère", c, "apparaît", count, "fois dans la chaîne.")