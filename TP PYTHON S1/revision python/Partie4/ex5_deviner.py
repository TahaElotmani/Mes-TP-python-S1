secret = 7
nombre = int(input("Devinez : "))
while nombre != secret:
    if nombre < secret:
        print("Trop petit")
    else:
        print("Trop grand")
    nombre = int(input("Devinez : "))
print("Bravo !")
