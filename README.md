# HAI716I-Projet2
# Projet 2, partie 1 : tournoi du dilemme du prisonnier itéré

Projet réalisé en Python (testé avec Python 3.11). Aucune bibliothèque externe n'est nécessaire.

## Fichiers

| Fichier | Rôle |
|---|---|
| `moteur.py` | matrices de gains, une partie, le tournoi tous contre tous, l'affichage |
| `strategies.py` | les 5 stratégies du cours + GRIM et TFT-GÉNÉREUX |
| `test.py` | vérifie le moteur avec l'exemple du cours (TFT contre ALL-D sur 10 tours = 18 contre 23) |
| `etape1.py` | tournoi de l'étape 1 (5 stratégies du cours) |
| `etape2.py` | tournoi de l'étape 2 (+ GRIM et TFT-GÉNÉREUX) |
| `etape3.py` | étape 3 : bruit de 5 % et chasse au cerf |
| `journal.md` | journal de bord (avec les captures) |
| `captures/` | captures d'écran des résultats |

## Relancer chaque tournoi

Depuis le dossier du projet :

    python test.py      # vérification du moteur : doit afficher (18, 23)
    python etape1.py    # étape 1
    python etape2.py    # étape 2
    python etape3.py    # étape 3 (bruit puis chasse au cerf)

Sous Windows, on peut remplacer `python` par `py`.

La graine aléatoire est fixée à 42 : chaque commande redonne exactement les résultats du journal.
---

# Partie 2 : sujet B, le jeu du tee-shirt

Simulation d'une population d'agents qui doivent se mettre d'accord sur une couleur de tee-shirt sans chef ni vue d'ensemble (cours 5). Tous les fichiers sont dans le dossier `partie2/`. Python 3, aucune bibliothèque externe.

## Fichiers

| Fichier | Rôle |
|---|---|
| `jeu.py` | la population, les paires, les gains, la mémoire, un tour, une partie |
| `regles.py` | les règles de mise à jour : majorité simple, récompense cumulée (cours), gagne-reste perd-change, imitation |
| `test.py` | vérifications du jeu et des règles |
| `etape1.py` | étape 1 : règles du cours |
| `etape2.py` | étape 2 : nouvelles règles |
| `etape3.py` | étape 3 : têtus et longueur de la mémoire |
| `journal.md` | journal de bord de la partie 2 (avec les captures) |
| `captures/` | captures d'écran des résultats |

## Relancer chaque simulation

Depuis le dossier du dépôt :

    cd partie2
    python etape1.py    # étape 1
    python etape2.py    # étape 2
    python etape3.py    # étape 3 (têtus puis mémoire)

Sous Windows, on peut remplacer `python` par `py`.

## Paramètres

| Paramètre | Valeur |
|---|---|
| Nombre d'agents | 100 |
| Longueur de la mémoire | 10 (étape 3 : 1, 3, 10 et 30) |
| Gains | +1 si même couleur ; défaite = -1 (0 pour la configuration RÉCOMPENSE(0) de l'étape 1) |
| Nombre maximal de tours | 1000 |
| Graines | 0 à 99 : 100 parties par configuration, graine fixée au début de chaque partie |
| Têtus (étape 3) | 5 % des agents, toujours rouges |

Avec ces graines, chaque commande redonne exactement les résultats du journal.