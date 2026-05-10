# Initialiser une liste vide
print("Entrer 5 valeurs : ")
valeurs = []

# Demander 5 valeurs à l'utilisateur
for i in range(5):
    nombre = float(input(f"Entrez la valeur {i+1} : "))
    valeurs.append(nombre)

# Trouver la valeur maximale
max_valeur = valeurs[0]
for v in valeurs:
    if v > max_valeur:
        max_valeur = v

# Afficher le résultat
print("La valeur maximale est :", max_valeur)
#max parmi 7 valeurs
valeurs = []
print("Entrer 7 valeurs : ")
for i in range(7):
    nombre = float(input(f"Entrez la valeur {i+1} : "))
    valeurs.append(nombre)
    if nombre > max_valeur:
        max_valeur = nombre
print("La valeur maximale est :", max_valeur)

