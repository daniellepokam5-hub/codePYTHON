import time
import statistics
import random

# Fichier des phrases (tu peux les modifier)
PHRASES_DEBUTANT = [
    "il fait beau",
    "le ciel est bleu", 
    "bonjour tout le monde",
    "j'aime le python",
    "au revoir les amis"
]

PHRASES_INTERMEDIAIRE = [
    "il fait beau avec le ciel bleu",
    "j'aime programmer en python tous les jours",
    "le chat dort sur le canapé rouge",
    "nous allons manger une pizza ce soir"
]

PHRASES_AVANCE = [
    "il fait beau avec le ciel bleu et des zigzags de nuages",
    "la programmation python est facile et très amusante pour tous",
    "les étudiants apprennent rapidement les concepts de base en informatique"
]

def compter_mots(phrase):
    """Compte le nombre de mots"""
    return len(phrase.split())

def get_phrases_by_niveau(niveau):
    """Retourne les phrases selon le niveau"""
    if niveau == "debutant":
        return PHRASES_DEBUTANT
    elif niveau == "intermediaire":
        return PHRASES_INTERMEDIAIRE
    else:
        return PHRASES_AVANCE

def jeu_tape(niveau):
    """Jeu principal : 10 essais"""
    print(f"\n{'='*50}")
    print(f"NIVEAU {niveau.upper()} ({compter_mots(get_phrases_by_niveau(niveau)[0])} mots)")
    print('='*50)
    
    phrase = input("\nSaisissez la phrase pour vous entraîner : ").strip()
    temps = []
    succes = 0
    temps_precedent = float('inf')
    
    for i in range(10):
        print(f"\n ESSAI {i+1}/10")
        #debinput("Appuyez sur ENTRÉE quand prêt...")

        debut = time.time()
        saisie = input("Tapez MAINTENANT : ").strip()
        fin = time.time()

        temps_tape = fin - debut
        temps.append(temps_tape)

        if saisie.lower() == phrase.lower():
            succes += 1
            if temps_tape < temps_precedent:
                print(f"PARFAIT ! Nouveau record ! ({temps_tape:.2f}s)")
                temps_precedent = temps_tape
            else:
                print(f"Bien ! ({temps_tape:.2f}s)")
        else:
            fautes = sum(a != b for a, b in zip(saisie.lower(), phrase.lower()))
            fautes += abs(len(phrase) - len(saisie))  # gérer longueur différente
            print(f"{fautes} fautes")

        print("-" * 30)

    # Résultats finaux
    print(f"\n RÉSULTATS FINAUX")
    print(f" Succès : {succes}/10")
    print(f"Temps moyen : {statistics.mean(temps):.2f}s")
    print(f" Meilleur temps : {min(temps):.2f}s")
    print(f" Pire temps : {max(temps):.2f}s")
    
    if succes == 10:
        print("CHAMPION DU MONDE ! Score parfait !")
    elif succes >= 8:
        print(" EXCELLENT ! Passe au niveau supérieur !")
    elif succes >= 5:
        print(" Bien joué ! Continue l'entraînement")
    else:
        print(" Courage ! Recommence pour progresser")

# Lancement du jeu
print(" JEU DE VITESSE DE SAISIE - PYTHON")
print("Niveaux disponibles :")
print("• débutant (<10 mots)")
print("• intermédiaire (11-20 mots)")
print("• avance (>20 mots)")

while True:
    niveau = input("\nChoisissez niveau (ou 'quit' pour arrêter) : ").lower()
    if niveau in ['quit', 'q', 'stop']:
        print(" À bientôt !")
        break
    if niveau in ['debutant', 'intermediaire', 'avance']:
        jeu_tape(niveau)
    else:
        print(" Niveau invalide ! Essayez 'debutant', 'intermediaire' ou 'avance'")
