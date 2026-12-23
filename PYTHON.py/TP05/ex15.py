identifiant = "  p001-2026  "

# 1. Afficher la chaîne initiale
print("Chaîne initiale :", identifiant)

# 2. Supprimer les espaces au début et à la fin
identifiant = identifiant.strip()
print("Après strip :", identifiant)

# 3. Convertir en majuscules
identifiant = identifiant.upper()
print("En majuscules :", identifiant)

# 4. Remplacer le tiret par _
identifiant = identifiant.replace("-", "_")
print("Après remplacement :", identifiant)

# 5. Vérifier si la chaîne commence par P001
print("Commence par P001 :", identifiant.startswith("P001"))

# 6. Vérifier si la chaîne contient 2026
print("Contient 2026 :", "2026" in identifiant)

# 7. Afficher le résultat final
print("Résultat final :", identifiant)