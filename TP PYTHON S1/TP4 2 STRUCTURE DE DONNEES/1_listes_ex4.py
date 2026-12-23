patient_A = [36.8, 37.2, 37.0, 36.9]
patient_B = [37.1, 38.0, 37.5, 37.3]
mesures = patient_A + patient_B
print(mesures)
print("Moyenne :", sum(mesures) / len(mesures))
print("Max :", max(mesures))
print("Min :", min(mesures))
for m in mesures:
    if m > 37.5:
        print(m)
triees = mesures.copy()
triees.sort()
print(triees)
