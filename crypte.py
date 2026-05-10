def nettoyer_message(msg: str) -> str:
    # Met en majuscules et enlève tout ce qui n'est pas une lettre
    msg = msg.upper()
    res = ""
    for c in msg:
        if 'A' <= c <= 'Z':
            res += c
    return res

def chiffrer_cesar(message: str, cle: int) -> str:
    message = nettoyer_message(message)
    res = ""
    for c in message:
        if c == ' ':
            res += ' '
        else:
            pos = ord(c) - ord('A')
            new_pos = (pos + cle) % 26
            res += chr(ord('A') + new_pos)
    return res


# ---- Programme principal V1 ----
message = input("Saisir le message clair : ")
cle = int(input("Saisir la clé (un chiffre) : "))

crypte = chiffrer_cesar(message, cle)
print("Message crypté :", crypte)


# ---- Version avec clé répétée ----
print("\n--- Chiffrement avec clé répétée ---\n")
def chiffrer_cle_repetee(message: str, cle_str: str) -> str:
    message = nettoyer_message(message)

    cle = [int(ch) for ch in cle_str if ch.isdigit()]
    if not cle:
        raise ValueError("La clé doit contenir au moins un chiffre.")

    res = ""
    n = len(cle)
    j = 0  # index pour la clé

    for c in message:
        if c == ' ':
            res += ' '
        else:
            decalage = cle[j % n]
            pos = ord(c) - ord('A')
            new_pos = (pos + decalage) % 26
            res += chr(ord('A') + new_pos)
            j += 1  # on avance la clé seulement pour les lettres

    return res


# ---- Programme principal V2 ----
message = input("Saisir le message clair : ")
cle = input("Saisir la clé (plusieurs chiffres, ex 423) : ")

crypte = chiffrer_cle_repetee(message, cle)
print("Message crypté :", crypte)
