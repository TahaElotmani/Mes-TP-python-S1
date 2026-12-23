temperatures = [36.8, 37.1, 37.5, 38.2, 37.9, 37.4]
print(temperatures)
print("Première :", temperatures[0], "Dernière :", temperatures[-1])
print("3e heure :", temperatures[2])
temperatures.append(37.2)
temperatures[1] = 37.0
temperatures.remove(38.2)
print("Nombre :", len(temperatures))
print("Moyenne :", sum(temperatures) / len(temperatures))
print("Max :", max(temperatures), "Min :", min(temperatures))
for t in temperatures:
    if t > 37.5:
        print(t)
