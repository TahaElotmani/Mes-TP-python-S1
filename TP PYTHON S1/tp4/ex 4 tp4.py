chaine = input("Chaîne principale : ")
motif = input("Motif : ")
trouve = False

for i in range(len(chaine) - len(motif) + 1):
    egales = 0
    for j in range(len(motif)):
        if chaine[i + j] == motif[j]:
            egales = egales + 1
    if egales == len(motif):
        print("Motif trouvé à la position", i)
        trouve = True

if trouve == False:
    print("Motif non trouvé")