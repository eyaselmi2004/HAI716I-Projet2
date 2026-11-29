# Lancer : py etape1.py

from moteur import tournoi, afficher_classement, afficher_duels
from strategies import STRATEGIES_COURS

# tournoi principal : chaque stratégie joue aussi contre elle-même 
print("=== Étape 1 : avec parties contre soi-même ===")
totaux, duels = tournoi(STRATEGIES_COURS)   # tournoi renvoie les totaux et les duels
afficher_classement(totaux)

# tableau des duels 
print("Score moyen par partie (ligne contre colonne) :")
afficher_duels(duels)

# on relance sans les parties contre soi meme
print()
print("=== Étape 1 : sans parties contre soi-même ===")
totaux2, duels2 = tournoi(STRATEGIES_COURS, contre_soi=False)
afficher_classement(totaux2)