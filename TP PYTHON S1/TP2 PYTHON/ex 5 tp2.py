#exercice 5 :programme qui verifie si un nmbre appartient a l'intervalle [0,20]
#debut
n = float(input("Entrez un nombre : "))
if 0 <= n <= 20:
    print("Le nombre appartient à l'intervalle [0, 20].")
else:
    print("Le nombre n'appartient pas à l'intervalle [0, 20].")