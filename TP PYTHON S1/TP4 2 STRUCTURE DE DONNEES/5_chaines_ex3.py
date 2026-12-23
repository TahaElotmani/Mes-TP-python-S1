phrase = input("Phrase biomédicale : ")
print(phrase.upper())
print(phrase.lower())
print("Caractères :", len(phrase))
mots = phrase.split()
print("Mots :", len(mots))
voyelles = 0
for c in phrase.lower():
    if c in "aeiouyàâéèêëîïôùûü":
        voyelles = voyelles + 1
print("Voyelles :", voyelles)
plus_long = ""
for mot in mots:
    print(mot)
    if len(mot) > len(plus_long):
        plus_long = mot
print("Mot le plus long :", plus_long)
