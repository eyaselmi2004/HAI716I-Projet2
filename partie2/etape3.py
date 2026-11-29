#lancer : py etape3.py



from jeu import jouer_partie
from regles import majorite_simple

N = 100
MAX_TOURS = 1000
GRAINES = range(100)


def experience(nom, m, part_tetus):
    tours_convergees = []
    rouge = 0
    bleu = 0
    for graine in GRAINES:
        tours, couleur = jouer_partie(N, majorite_simple, m, MAX_TOURS, graine, -1, part_tetus)
        if couleur is not None:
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
    print("victoires rouge :", rouge, "/ victoires bleu :", bleu)
    print()


# --- modification 1 : têtus ---
experience("SANS TETUS (référence, m = 10)", 10, 0)
experience("5 % DE TETUS ROUGES (m = 10)", 10, 0.05)

# --- modification 2 : longueur de la mémoire ---
for m in [1, 3, 10, 30]:
    experience("MEMOIRE m = " + str(m), m, 0)
