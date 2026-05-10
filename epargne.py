capital_initiale = 8000
taux = 0.03
duree = 18

capital = capital_initiale
# capital = capital*(1+taux)
for annee in range(duree):
    capital *= (1 + taux)
# f-string permet d'inserer des variables
print(f"Au bout de {duree} ans, le capital sera de {capital :.2f} euros.")    
