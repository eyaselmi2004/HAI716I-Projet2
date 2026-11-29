import random 
from jeu import creer_population, tous_pareils, jouer_tour, jouer_partie

random.seed(42)
pop = creer_population(10)
print(pop)
print(tous_pareils(pop))

pop_rouge = [{'couleur': 'R', 'memoire': []} for i in range(10)]
print(tous_pareils(pop_rouge))

def garder(memoire, couleur):
    return couleur

random.seed(42)
pop = creer_population(6)
jouer_tour(pop, garder, 10)
for agent in pop:
    print (agent)


print(jouer_partie(10, garder, 10, 50, 42))
print(jouer_partie(10, garder, 10, 50, 42))

