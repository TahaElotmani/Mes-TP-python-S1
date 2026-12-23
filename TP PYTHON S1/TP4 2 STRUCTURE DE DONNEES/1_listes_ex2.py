frequences = [72, 75, 80, 78, 85, 90, 76, 82]
print(frequences)
frequences.append(88)
frequences.sort()
print("Croissant :", frequences)
frequences.sort(reverse=True)
print("Décroissant :", frequences)
print("Nombre de 80 :", frequences.count(80))
if 90 in frequences:
    print("90 existe")
else:
    print("90 n'existe pas")
superieures = []
for f in frequences:
    if f > 80:
        superieures.append(f)
print(superieures)
print("Moyenne :", sum(frequences) / len(frequences))
