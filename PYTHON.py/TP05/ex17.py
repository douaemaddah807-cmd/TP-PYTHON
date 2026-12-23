phrase = input("Saisir une phrase biomédicale : ")

# 1. Afficher en majuscules
print("Majuscules :", phrase.upper())

# 2. Afficher en minuscules
print("Minuscules :", phrase.lower())

# 3. Compter le nombre de caractères
print("Nombre de caractères :", len(phrase))

# 4. Compter le nombre de mots
mots = phrase.split()
print("Nombre de mots :", len(mots))

# 5. Compter le nombre de voyelles
voyelles = "aeiouyAEIOUY"
compteur = 0

for lettre in phrase:
    if lettre in voyelles:
        compteur = compteur + 1

print("Nombre de voyelles :", compteur)

# 6. Afficher les mots séparément
for mot in mots:
    print(mot)

# 7. Afficher le mot le plus long
plus_long = mots[0]

for mot in mots:
    if len(mot) > len(plus_long):
        plus_long = mot

print("Le mot le plus long :", plus_long)