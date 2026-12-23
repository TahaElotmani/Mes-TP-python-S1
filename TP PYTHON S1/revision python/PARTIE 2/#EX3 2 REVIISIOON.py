p_h_t = int(input("Entrez le prix hors taxes : "))
tva = int(input("Entrez le taux de TVA (en pourcentage) : "))
TTC = p_h_t * (1 + tva / 100)
print("Le prix TTC est :", TTC)