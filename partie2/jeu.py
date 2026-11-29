import random 

COULEURS = ['R' , 'B']

# 1) Les agents et la population(=une liste d'agents)
def creer_population(n, part_tetus=0):
    population = []
    nb_tetus = int(n * part_tetus)    
    for i in range(n):
        if i < nb_tetus:
            # les premiers agents sont les tetus :rouges pour toujours
            agent = {'couleur': 'R', 'memoire': [], 'tetu': True}
        else:
            couleur = random.choice(COULEURS)
            agent = {'couleur': couleur, 'memoire': [], 'tetu': False}
        population.append(agent)
    return population

def tous_pareils(population):
    premiere = population[0]['couleur']
    for agent in population:
        if agent['couleur'] != premiere:
            return False
    return True

GAIN_GAGNE = 1 # meme couleur que le partenaire 
GAIN_PERDU = -1 #couleur diff

# 2) Un tour de jeu
#regle: une fonction qui recoit(memoire,couleur_actuelle) et renvoie la nouvelle couleur
def jouer_tour(population, regle, m, gain_perdu=GAIN_PERDU):
    
    random.shuffle(population)
    for i in range(0, len(population), 2):
        a = population[i]
        b = population[i + 1]

        if a['couleur'] == b['couleur']:
            gain = GAIN_GAGNE
        else:
            gain = gain_perdu

        a['memoire'].append((a['couleur'], b['couleur'], gain))
        b['memoire'].append((b['couleur'], a['couleur'], gain))

        if len(a['memoire']) > m:
            a['memoire'].pop(0)
        if len(b['memoire']) > m:
            b['memoire'].pop(0)

    for agent in population:
        if agent['tetu']:
            continue          # un tetu ne change jamais de couleur
        agent['couleur'] = regle(agent['memoire'], agent['couleur'])


# 3) Une partie complète
def jouer_partie(n, regle, m, max_tours, graine, gain_perdu=GAIN_PERDU, part_tetus=0):
    random.seed(graine)
    population = creer_population(n, part_tetus)

    tours = 0
    # on joue tant que tout le monde n'est pas pareil et qu'on n'a pas atteint le max
    while not tous_pareils(population) and tours < max_tours:
        jouer_tour(population, regle, m, gain_perdu)
        tours += 1

    if tous_pareils(population):
        return tours, population[0]['couleur']   # convergé : tous ont cette couleur
    return tours, None