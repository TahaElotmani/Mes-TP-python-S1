#exercice 8 : lire quatre entier et afficher le plus grand
#debut
max_val = int(input("Entrez le 1er entier : "))
val = int(input("Entrez le 2ème entier : "))
if val > max_val:
    max_val = val
val = int(input("Entrez le 3ème entier : "))
if val > max_val:
    max_val = val
val = int(input("Entrez le 4ème entier : "))
if val > max_val:
    max_val = val
print(f"Le plus grand entier est : {max_val}")