equip = ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"]
print(equip)
equip.append("Défibrillateur")
equip.remove("Scanner")
if "ECG" in equip:
    print("ECG existe")
for e in equip:
    if len(e) > 8:
        print(e)
print("Total :", len(equip))
copie = equip.copy()
print(equip)
print(copie)
