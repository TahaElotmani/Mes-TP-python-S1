appareil_1 = (72, 75, 78, 80)
appareil_2 = (74, 76, 79, 82)
print("Identiques :", appareil_1 == appareil_2)
toutes = appareil_1 + appareil_2
print(toutes)
print("Appareil 1 :", appareil_1)
print("Appareil 2 :", appareil_2)
m1 = sum(appareil_1) / len(appareil_1)
m2 = sum(appareil_2) / len(appareil_2)
print(m1, m2)
if m1 > m2:
    print("Appareil 1 plus élevé")
elif m2 > m1:
    print("Appareil 2 plus élevé")
else:
    print("Moyennes égales")
