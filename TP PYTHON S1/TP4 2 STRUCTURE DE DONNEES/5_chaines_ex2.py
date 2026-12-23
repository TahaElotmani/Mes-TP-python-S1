rapport = """Patient : Ahmed
Examen : ECG
Frequence cardiaque : 78
Resultat : Normal"""
print(rapport)
print("Caractères :", len(rapport))
print("ECG :", rapport.count("ECG"))
print("Normal" in rapport)
nouveau = rapport.replace("Normal", "À vérifier")
print(nouveau)
print(rapport.splitlines())
