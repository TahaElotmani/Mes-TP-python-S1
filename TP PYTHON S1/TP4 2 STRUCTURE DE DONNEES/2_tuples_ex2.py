resultat = ("ECG001", "Patient A", 78, "Normal")
ident, nom, freq, etat = resultat
print(ident)
print(nom)
print(freq)
print(etat)
ident, nom = nom, ident
print(ident, nom)
nouveau = (resultat[0], freq, etat)
complet = nouveau + ("21/12/2026",)
print(complet)
