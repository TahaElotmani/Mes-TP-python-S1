patient = ("P001", "Ahmed", 25, 1.75, 70.5)
print(patient)
print("ID :", patient[0])
print("Nom :", patient[1])
print("Âge :", patient[2])
print("Taille :", patient[3], "Poids :", patient[4])
print("Nombre d'éléments :", len(patient))
print("Ahmed" in patient)
# patient[2] = 26 donne une erreur TypeError : un tuple n'est pas modifiable
