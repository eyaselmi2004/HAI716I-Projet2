import random 
from jeu import creer_population, tous_pareils, jouer_tour, jouer_partie
from regles import majorite_simple, recompense_cumulee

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

# j'ai vu 2 bleus et 1 rouge -> la majorité dit bleu
mem = [('R', 'B', -1), ('R', 'B', -1), ('R', 'R', 1)]
print(majorite_simple(mem, 'R'))      

# en portant rouge : -1 -1 +1 = -1 ; bleu jamais porté = 0 -> 0 > -1 -> bleu
print(recompense_cumulee(mem, 'R'))    

# de vraies parties : elles doivent converger (une couleur, pas None)
print(jouer_partie(100, majorite_simple, 10, 2000, 42))
print(jouer_partie(100, recompense_cumulee, 10, 2000, 42))
print(jouer_partie(100, recompense_cumulee, 10, 2000, 42, 0))   