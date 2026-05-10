import random
print("Nous commencons par des phrases rommantiques : ")
Nom = [
    "Vos yeux","Vos sourires","Vos cheveux","Vos mains","Vos regards"
]
Verbe = [
    "sont tels","me font penser à", "m'évoquent", "me font perdre dans", "me donnent", "me conduisent à","me apportent","m'amènent à","me font penser à"
]
Complement = [
    "un air de Mozart","un clair de lune","un coucher de soleil","une aurore boréale","une sonate de Bach","un concerto de Vivaldi"
]
Adjectif = [
    "magnifique","féérique", "magique", "fabuleux", "extraordinaire","inimaginable","incroyable"
]
Complement_temps = [
    "à Acapulco","sur les hauts plateaux tibétains","dans la baie du Mékong","au bord de la Seine","au sommet de la tour Eiffel", "dans la roseraie unique du monde","dans le pays immaginaire","sur le port d'Amsterdam","au sommet d'Himalaya"
]

print(random.choice(Nom))
print(random.choice(Verbe))
print(random.choice(Complement))
print(random.choice(Adjectif))
print(random.choice(Complement_temps))