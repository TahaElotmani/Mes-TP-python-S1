identifiant = " p001-2026 "
print(identifiant)
resultat = identifiant.strip().upper().replace("-", "_")
print(resultat.startswith("P001"))
print("2026" in resultat)
print(resultat)
