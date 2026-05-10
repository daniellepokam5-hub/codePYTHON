# ===============================
# Fonction de vérification Luhn
# ===============================
def verifie_luhn(numero):
    somme = 0
    alterne = False

    # On parcourt le numéro de droite à gauche
    for chiffre in reversed(numero):
        chiffre = int(chiffre)

        if alterne:
            chiffre = chiffre * 2
            if chiffre > 9:
                chiffre = chiffre - 9

        somme += chiffre
        alterne = not alterne

    return somme % 10 == 0


# ===============================
# Fonction pour déterminer le type de carte
# ===============================
def type_carte(numero):
    if numero.startswith("4") and len(numero) == 16:
        return "Visa"
    elif numero[:2] in ["51", "52", "53", "54", "55"] and len(numero) == 16:
        return "MasterCard"
    elif numero[:2] in ["34", "37"] and len(numero) == 15:
        return "American Express"
    else:
        return "Type de carte inconnu"


# ===============================
# Programme principal
# ===============================
numero = input("Entrez le numéro de carte bancaire : ")

# Suppression des espaces
numero = "".join(numero.split())

# Vérification du format
if not numero.isdigit():
    print("Erreur : le numéro doit contenir uniquement des chiffres")
else:
    # Affichage du type de carte
    carte = type_carte(numero)
    print("Type de carte :", carte)

    # Vérification Luhn
    if verifie_luhn(numero):
        print("Code d’authenticité : VALIDE (Luhn OK)")
    else:
        print("Code d’authenticité : INVALIDE (Luhn incorrect)")
