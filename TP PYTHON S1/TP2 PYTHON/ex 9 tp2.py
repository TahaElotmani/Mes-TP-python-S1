#ex 9
#debut 
char = input("Entrez un caractère : ")

if len(char) == 1:
    if char.isupper():
        print("C'est une lettre majuscule.")
    elif char.islower():
        print("C'est une lettre minuscule.")
    else:
        print("Autre caractère")
else:
    print("Veuillez saisir un seul caractère.")