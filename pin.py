def verifier_pin(pin_correct):
    tentatives = 3
    while tentatives > 0:
        pin = input("Entrez votre code PIN : ")
        if pin == pin_correct:
            print("PIN correct. Accès autorisé.\n")
            return True
        else:
            tentatives -= 1
            print(f"PIN incorrect. Tentatives restantes : {tentatives}")
    return False

def retrait(solde):
    montant = float(input("Montant à retirer : "))

    # Boucle tant que le montant dépasse la limite
    while montant > 300 or montant <= 0:
        if montant <= 0:
            print("Montant invalide.")
        else:
            print("Entrer un autre montant, le retrait est limité à 300 €.")
        montant = float(input("Nouveau montant : "))

    # Vérification du solde
    if montant > solde:
        print("Solde insuffisant.")
    else:
        solde -= montant
        print(f"Retrait effectué. Nouveau solde : {solde} €")

    return solde


def depot(solde):
    montant = float(input("Montant à déposer : "))

    # Boucle tant que le montant dépasse la limite ou est invalide
    while montant > 2000 or montant <= 0:
        if montant <= 0:
            print("Montant invalide.")
        else:
            print("Entrer un autre montant, le dépôt est limité à 2000 €.")
        montant = float(input("Nouveau montant : "))

    solde += montant
    print(f"Dépôt effectué. Nouveau solde : {solde} €")

    return solde



def afficher_solde(solde):
    print(f"Solde actuel : {solde} €")


def afficher_menu():
    print("\n----- SIMULATEUR DE DISTRIBUTEUR DE BILLETS -----")
    print("1. Retrait")
    print("2. Dépôt")
    print("3. Consulter le solde")
    print("4. Annuler")

def main():
    PIN_CORRECT = "1234"
    solde = 1000.0

    if not verifier_pin(PIN_CORRECT):
        print("Carte bloquée.")
        return

    while True:
        afficher_menu()
        choix = input("Votre choix : ")

        if choix == "1":
            solde = retrait(solde)

        elif choix == "2":
            solde = depot(solde)

        elif choix == "3":
            print(f"Votre solde est : {solde} €")

        elif choix == "4":
            print("Merci. Au revoir.")
            break

        else:
            print("Choix invalide.")


# Lancer le programme
main()    