def max_valeur(v1, v2):
    if v1 > v2:
        return v1
    else:
        return v2
def saisis_positive():
    print("Entrer 5 valeurs : ")
    valeurs = []
    while len(valeurs) < 5:
            nombre = float(input(f"Entrez la valeur {len(valeurs)+1} : "))
            if nombre >= 0:
                valeurs.append(nombre)
            else:
                print("Veuillez entrer une valeur positive.")
    return valeurs
print("La valeur maximale est :", max_valeur(saisis_positive()[0], saisis_positive()[1]))
