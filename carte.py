#choisi aléatoirement un element dans la liste
import random
print ("Entrer le numero de la carte :")
chiffre = ["1","2","3","4","5","6","7","8","9"]
numero = [5426807259102792]

for i in(0,16,2):


groupes = [numero[i:i+4] for i in range(0, len(numero), 4)]

emetteur = ["Visa","Mastercard","American Express"]
#verification de la longueur
if len(numero) < 6 or not numero.isdigit():
   print("Numéro invalide")
else:
    emetteur = numero[:6]
    print("Les 6 premiers chiffres (émetteur) sont :", emetteur)



if chiffre == 4:
   print("Visa")
   if chiffre == 5:
      print("Mastercard")
      if chiffre == 3:
         print ("American Express")
 
         print ("Le numéro n'est pas valide")  


