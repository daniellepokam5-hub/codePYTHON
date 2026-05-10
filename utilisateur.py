#Declaration des variables
nom = input("Entrez votre nom d'utilisateur: ")


if ((nom == "alfred") or (nom == "berbert")):
    mot_de_passe = input("Entrez votre mot de passe : ")
    if nom=="alfred" and mot_de_passe == "aa123":
        print("Bienvenue!")
    elif nom == "bebert" and mot_de_passe == "bb123":
        print("Bienvenue!")
    else:
        print("mot de passe non OK")    
else:
    print("utilisateur non reconnu")
