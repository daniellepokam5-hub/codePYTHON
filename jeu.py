import random

# Tirage du nombre secret
nombre_secret = random.randint(1, 100)

essais_max = 5
essai = 1
trouve = False
print(nombre_secret)
print("Jeu du nombre secret")
print("J'ai choisi un nombre entre 1 et 100.")
print("Tu as 5 essais pour le trouver.\n")



#la recherche du nombre secret en effectuant plusieurs essaies
#tant que le nombre d’essais n’est pas dépassé et tant que le nombre n’est pas trouvé
while essai <= essais_max and not trouve:
    try:
        proposition = int(input(f"Essai {essai}/{essais_max} - Ton nombre : "))

        if proposition < nombre_secret:
            print("Trop petit\n")
        elif proposition > nombre_secret:
            print("Trop grand\n")
        else:
            # si le nombre est trouvé affiche le 
            print(f"Bravo ! Tu as trouvé le nombre {nombre_secret} en {essai} essai(s).")
            trouve = True

        essai += 1
#si l'utilisateur entre autre chose
    except ValueError:
        print("Veuillez entrer un nombre valide.\n")

# Si l'utilisateur n'a pas trouvé
if not trouve:
    print(f"Perdu ! Le nombre secret était {nombre_secret}.")
