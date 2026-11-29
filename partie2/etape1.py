#100 parties (graines 0 à 99) pour chaque configuration
#lancer : py etape1.py



from jeu import jouer_partie
from regles import majorite_simple, recompense_cumulee

N = 100            # nbr d'agents
M = 10             # longueur de la mémoire
MAX_TOURS = 1000   
GRAINES = range(100)


def experience(nom, regle, gain_perdu):
    tours_convergees = []   # nbr de tours des parties qui ont convergé
    rouge = 0               # nbr de parties gagnées par le rouge
    bleu = 0
    non_convergees = 0
    for graine in GRAINES:
        tours, couleur = jouer_partie(N, regle, M, MAX_TOURS, graine, gain_perdu)
        if couleur is None:
            non_convergees += 1
        else:
            tours_convergees.append(tours)
            if couleur == 'R':
                rouge += 1
            else:
                bleu += 1

    print("===", nom, "===")
    print("parties convergées :", len(tours_convergees), "/", len(GRAINES))
    if len(tours_convergees) > 0:
        moyenne = sum(tours_convergees) / len(tours_convergees)
        print("tours (parties convergées) : moyenne", round(moyenne, 1),
              "/ min", min(tours_convergees), "/ max", max(tours_convergees))
    print("victoires rouge :", rouge, "/ victoires bleu :", bleu,
          "/ non convergées :", non_convergees)
    print()


# ces lignes ne s'exécutent que si on lance "py etape1.py"
# (pas quand etape2.py importe la fonction experience)
if __name__ == '__main__':
    experience("MAJORITE", majorite_simple, -1)
    experience("RECOMPENSE (défaite = -1)", recompense_cumulee, -1)
    experience("RECOMPENSE (défaite = 0)", recompense_cumulee, 0)