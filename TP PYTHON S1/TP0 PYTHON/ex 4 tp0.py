#Exercice 4 : Conversion du temps d’une expérience
#debut
time = input("Entrez le temps de l'expérience en minutes : ")
time = float(time)
time_Hours = time // 60
time_Minutes = time % 60
print("Le temps de l'expérience est de : ", time_Hours, " heures et ", time_Minutes, " minutes.")