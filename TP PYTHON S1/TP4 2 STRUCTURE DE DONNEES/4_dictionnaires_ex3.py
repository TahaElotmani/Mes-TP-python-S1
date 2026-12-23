constantes = {"temperature": 37.2, "frequence_cardiaque": 78,
              "frequence_respiratoire": 16, "saturation_oxygene": 98}
print(constantes)
print(constantes["temperature"])
constantes["frequence_cardiaque"] = 82
constantes["pression_arterielle"] = "12/8"
for cle in constantes:
    print(cle, ":", constantes[cle])
somme = 0
nombre = 0
for valeur in constantes.values():
    if type(valeur) != str:
        somme = somme + valeur
        nombre = nombre + 1
print("Moyenne :", somme / nombre)
noms = list(constantes.keys())
print(noms)
