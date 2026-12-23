equipements = {"ECG001": "Fonctionnel", "IRM001": "En maintenance",
               "SCN001": "Fonctionnel", "ECH001": "Hors service"}
print(equipements)
print(equipements["IRM001"])
equipements["DEF001"] = "Fonctionnel"
equipements["ECH001"] = "En maintenance"
del equipements["SCN001"]
compteur = 0
for code in equipements:
    if equipements[code] == "Fonctionnel":
        print(code)
        compteur = compteur + 1
print("Total :", len(equipements))
print("Fonctionnels :", compteur)
