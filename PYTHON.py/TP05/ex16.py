rapport = """Patient : Ahmed
Examen : ECG
Frequence cardiaque : 78
Resultat : Normal"""

# 1. Afficher le rapport complet
print(rapport)

# 2. Compter le nombre de caractères
print("Nombre de caractères :", len(rapport))

# 3. Compter le nombre de fois où ECG apparaît
print("Nombre de ECG :", rapport.count("ECG"))

# 4. Vérifier si le rapport contient Normal
print("Contient Normal :", "Normal" in rapport)

# 5. Remplacer Normal par À vérifier
nouveau_rapport = rapport.replace("Normal", "À vérifier")
print(nouveau_rapport)

# 6. Séparer le rapport en lignes
lignes = rapport.splitlines()
print(lignes)