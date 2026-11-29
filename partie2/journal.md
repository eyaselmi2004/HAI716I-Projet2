# Journal de bord – HAI716I Projet 2, partie 2 (sujet B : le jeu du tee-shirt)

## 1. Protocole

| Paramètre | Valeur | Pourquoi |
|---|---|---|
| Nombre d'agents N | 100 | assez grand pour qu'il y ait une vraie population, assez petit pour que les simulations soient rapides ; pair pour former des paires |
| Mémoire m | 10 derniers tours | assez pour lisser le hasard d'une seule rencontre, assez court pour suivre les changements de la population |
| Gain | +1 si même couleur ; défaite = -1 (ou 0 selon la configuration) | -1 comme dans l'article de Shoham et Tennenholtz ; 0 testé pour comprendre son effet |
| Nombre maximal de tours | 1000 | une partie qui n'a pas convergé après 1000 tours est comptée comme « non convergée » |
| Graines | 0 à 99 (100 parties par configuration) | une seule partie dépend trop du hasard ; avec 100 on peut donner des moyennes et des pourcentages |
| Égalité dans une règle | l'agent garde sa couleur | éviter de changer sans raison |
| Déroulement d'un tour | d'abord toutes les paires jouent et remplissent leur mémoire, puis tous les agents mettent à jour leur couleur en même temps | personne ne change de couleur au milieu d'un tour ; ce choix explique aussi le résultat de l'étape 2 |

## 2. Étape 1 : le jeu de base

### Règles du cours (diapositive 49)

**MAJORITÉ SIMPLE**
- *Fonctionnement* : l'agent prend la couleur qu'il a vue le plus souvent chez ses partenaires (dans sa mémoire). En cas d'égalité, il garde sa couleur.
- *Origine* : cours 5, diapositive 49 (Shoham et Tennenholtz, 1992).
- *Devrait bien marcher* : quand une couleur est déjà un peu majoritaire, les agents la voient plus souvent et la rejoignent, ce qui renforce la majorité.
- *Devrait mal marcher* : quand la population est presque à 50/50, les agents voient autant de rouges que de bleus et hésitent.

**PLUS FORTE RÉCOMPENSE CUMULÉE**
- *Fonctionnement* : l'agent additionne, dans sa mémoire, les gains obtenus en portant rouge et ceux obtenus en portant bleu, et prend la couleur qui a le plus rapporté. En cas d'égalité, il garde sa couleur.
- *Origine* : cours 5, diapositive 49 (Shoham et Tennenholtz, 1992). Le cours dit qu'elle *« converge presque sûrement, reste stable, et ne fait perdre personne »*.
- *Devrait bien marcher* : comme la majorité, elle suit la couleur qui « marche ».
- *Devrait mal marcher* : si une défaite vaut 0, une couleur jamais portée vaut 0 aussi, donc un agent qui a gagné une fois avec sa couleur ne change presque jamais : la population peut se bloquer.

### Découverte : avec des gains +1 / -1, les deux règles sont identiques

En testant une partie (graine 42), les deux règles ont donné exactement le même résultat : `(16, 'R')`. Ce n'est pas un hasard. Chaque tour en mémoire ajoute à `total_rouge - total_bleu` :

| Je portais | Je vois | Effet | Sur total_rouge - total_bleu |
|---|---|---|---|
| rouge | rouge | +1 sur total_rouge | +1 |
| bleu | rouge | -1 sur total_bleu | +1 |
| rouge | bleu | -1 sur total_rouge | -1 |
| bleu | bleu | +1 sur total_bleu | -1 |

Un partenaire rouge compte toujours +1 et un partenaire bleu -1, quelle que soit ma couleur. Donc `total_rouge - total_bleu = (rouges vus) - (bleus vus)` : la récompense cumulée prend **toujours** la même décision que la majorité simple. Avec une défaite à 0, ce n'est plus le cas : sur la graine 42, la récompense cumulée ne converge pas en 2000 tours.

Je compare donc **trois configurations** : MAJORITÉ, RÉCOMPENSE (défaite -1) et RÉCOMPENSE (défaite 0).

### Prédiction (écrite avant le lancement)

- MAJORITÉ et RÉCOMPENSE(-1) donneront **exactement les mêmes résultats** sur les 100 graines (c'est démontré au-dessus).
- Elles devraient converger dans presque toutes les parties, en quelques dizaines de tours : une petite majorité de départ due au hasard est vue plus souvent, donc rejointe, donc renforcée.
- RÉCOMPENSE(0) devrait souvent **ne pas converger**, à cause du blocage.
- **Quelle couleur l'emporte ?** Environ moitié rouge, moitié bleu : le jeu est symétrique, c'est la couleur un peu plus nombreuse au départ, par hasard, qui devrait gagner.

### Résultats

Commande : `cd partie2` puis `py etape1.py` (100 agents, mémoire 10, 1000 tours max, graines 0 à 99)

![Résultats de l'étape 1](captures/etape1.png)

| Configuration | Convergées | Tours (moyenne / min / max) | Rouge / Bleu |
|---|---|---|---|
| MAJORITÉ | 100 / 100 | 21,3 / 9 / 43 | 57 / 43 |
| RÉCOMPENSE (défaite -1) | 100 / 100 | 21,3 / 9 / 43 | 57 / 43 |
| RÉCOMPENSE (défaite 0) | 0 / 100 | — | — |

### Comparaison avec ma prédiction : juste

- MAJORITÉ et RÉCOMPENSE(-1) donnent exactement les mêmes chiffres sur les 100 graines, ce qui confirme la démonstration.
- Elles convergent à chaque fois, en environ 21 tours : une petite majorité de départ est vue plus souvent, donc rejointe, donc renforcée. Un « effet boule de neige ».
- RÉCOMPENSE(0) ne converge jamais. Avec une défaite à 0, une couleur qui a rapporté au moins un point garde un total positif, alors que l'autre couleur, jamais essayée, vaut 0 : l'agent ne change plus. Le choix des gains n'est donc pas un détail : il décide si la règle fonctionne.

### Quelle couleur l'emporte ?

Ni l'une ni l'autre : 57 rouges et 43 bleus sur 100 parties. Ce n'est pas un vrai avantage du rouge : pour 100 tirages à pile ou face, on s'attend à 50 ± 5 environ, et 57 reste dans les fluctuations normales du hasard. Rien dans le code ne favorise une couleur. Le jeu est symétrique, et c'est la couleur un peu plus nombreuse au départ, par hasard, qui entraîne les autres. La convention qui émerge est donc **arbitraire** : personne ne l'a choisie, et elle aurait pu être l'autre. C'est exactement ce qu'est une convention.

## 3. Étape 2 : nouvelles règles

**GAGNE-RESTE, PERD-CHANGE**
- *Fonctionnement* : si j'ai gagné au dernier tour, je garde ma couleur ; si j'ai perdu, je change.
- *Origine* : c'est la stratégie PAVLOV (Nowak et Sigmund, 1993) qu'on retrouve dans le dilemme du prisonnier ; elle n'utilise que le dernier tour.
- *Devrait bien marcher* : quand une couleur est déjà très majoritaire, les rares agents de l'autre couleur perdent presque toujours et changent.
- *Devrait mal marcher* : quand deux agents de couleurs différentes se rencontrent, **les deux** changent, donc ils restent différents. Chaque agent rouge perdant devient bleu et chaque bleu perdant devient rouge : en moyenne, les deux mouvements se compensent, et il n'y a pas d'effet boule de neige.

**IMITATION**
- *Fonctionnement* : je prends la couleur de mon dernier partenaire.
- *Origine* : c'est le « modèle du votant » (voter model), un modèle classique de formation d'opinion.
- *Devrait bien marcher* : elle réagit très vite, une seule rencontre suffit pour changer.
- *Devrait mal marcher* : elle ne renforce pas la majorité. Si 60 % des agents sont rouges, en moyenne 60 % des agents prendront rouge au tour suivant : la proportion ne bouge qu'à cause du hasard. Elle devrait converger, mais beaucoup plus lentement que la majorité.

### Prédiction (écrite avant le lancement)

Les deux nouvelles règles n'ont pas d'effet boule de neige : en moyenne, la proportion de rouges ne change pas d'un tour à l'autre, elle ne bouge que par hasard. Je prédis donc qu'elles seront **beaucoup plus lentes** que la majorité (bien plus que 21 tours en moyenne), et qu'une partie d'entre elles **ne convergera pas** avant 1000 tours, surtout GAGNE-RESTE, PERD-CHANGE. La majorité simple restera la plus rapide et la plus sûre. La couleur gagnante restera environ 50/50.

### Résultats

Commande : `cd partie2` puis `py etape2.py` (100 agents, mémoire 10, 1000 tours max, graines 0 à 99)

![Résultats de l'étape 2](captures/etape2.png)

| Règle | Convergées | Tours (moyenne / min / max) |
|---|---|---|
| MAJORITÉ (référence) | 100 / 100 | 21,3 / 9 / 43 |
| GAGNE-RESTE, PERD-CHANGE | 0 / 100 | — |
| IMITATION | 0 / 100 | — |

### Comparaison avec ma prédiction

- La majorité reste la plus rapide et la plus sûre : **juste**.
- Les deux nouvelles règles sans effet boule de neige : **juste**.
- Elles convergent lentement : **faux**. Elles ne convergent **jamais**, sur aucune des 100 graines.

**Pourquoi elles ne convergent jamais.** Dans une paire rouge-bleu :
- avec l'IMITATION, le rouge copie le bleu et le bleu copie le rouge : ils **échangent** leurs couleurs ;
- avec GAGNE-RESTE, PERD-CHANGE, les deux ont perdu, donc les deux changent : ils **échangent** aussi leurs couleurs.

Une paire de même couleur ne change pas. Donc, avec ces deux règles, **le nombre de rouges reste exactement le même à chaque tour** : s'il y a 52 rouges au départ, il y en a 52 pour toujours, et la convergence est impossible. J'avais prédit une marche au hasard lente, mais les deux agents d'une paire mettent à jour leur couleur en même temps et se croisent, donc il n'y a même pas de hasard dans le nombre de rouges.

**Laquelle converge le plus vite, laquelle le plus sûrement ?** La majorité, sur les deux critères : elle **renforce** la couleur majoritaire (effet boule de neige), alors que les deux nouvelles règles se contentent de **réagir au dernier partenaire**, ce qui échange les couleurs sans jamais rien accumuler. Une règle qui utilise toute sa mémoire (majorité) fait mieux qu'une règle qui n'utilise que le dernier tour.

## 4. Étape 3 : modifications du jeu

Les deux modifications sont appliquées à la majorité simple, la seule règle qui converge (étapes 1 et 2). Les autres paramètres restent ceux du protocole : 100 agents, 1000 tours maximum, graines 0 à 99.

| Modification | Paramètres | Pourquoi ce choix |
|---|---|---|
| **Têtus** | 5 % des agents (5 sur 100) portent toujours du rouge et ne changent jamais | Tester si une petite minorité qui ne bouge jamais peut imposer sa couleur à toute la population, ou au contraire l'empêcher de se mettre d'accord. |
| **Mémoire** | longueur de la mémoire m = 1, 3, 10, 30 | La majorité utilise toute la mémoire : sa longueur devrait changer la vitesse. Avec m = 1, la majorité devient la même règle que l'imitation de l'étape 2. |

Je n'ai pas choisi le voisinage, qui demande d'écrire une grille, ni les gains asymétriques, faute de temps.

### Prédiction 1 : têtus (écrite avant le lancement)

Les têtus sont rouges, donc la population ne peut finir que **toute rouge** : le bleu ne peut jamais gagner. Mais je ne pense pas que le rouge gagne à chaque fois. Si, au départ, le hasard donne une majorité bleue, les agents bleus ne voient un rouge que rarement (les 5 têtus et quelques autres), donc la majorité les garde en bleu : la population se bloque avec 95 bleus et 5 têtus rouges, et la partie **ne converge pas**. Je prédis donc qu'**environ la moitié des parties** convergeront vers le rouge (un peu plus que la moitié, car les têtus font pencher le départ vers le rouge), et que les autres ne convergeront pas.

### Prédiction 2 : mémoire (écrite avant le lancement)

- **m = 1** : la majorité sur un seul partenaire, c'est prendre la couleur du dernier partenaire, donc exactement l'IMITATION de l'étape 2. Elle **ne convergera jamais** (le nombre de rouges reste fixe).
- **m = 3** : la majorité redevient possible, donc la population converge, plutôt vite car les agents réagissent à leurs trois dernières rencontres.
- **m = 10** : comme l'étape 1, environ 21 tours.
- **m = 30** : les agents tiennent compte de rencontres plus anciennes, ils réagissent plus lentement aux changements : je prédis une convergence **plus lente** qu'avec m = 10, mais toujours sûre.

### Résultats

Commande : `cd partie2` puis `py etape3.py` (majorité simple, 100 agents, 1000 tours max, graines 0 à 99)

![Résultats de l'étape 3](captures/etape3.png)

| Configuration | Convergées | Tours (moyenne / min / max) | Rouge / Bleu |
|---|---|---|---|
| Sans têtus, m = 10 (référence) | 100 / 100 | 21,3 / 9 / 43 | 57 / 43 |
| 5 % de têtus rouges, m = 10 | 92 / 100 | 17,3 / 9 / 31 | 92 / 0 |
| m = 1 | 0 / 100 | — | — |
| m = 3 | 100 / 100 | 18,6 / 10 / 33 | 58 / 42 |
| m = 10 | 100 / 100 | 21,3 / 9 / 43 | 57 / 43 |
| m = 30 | 100 / 100 | 24,6 / 9 / 76 | 57 / 43 |

Vérification : la ligne de référence donne les mêmes chiffres qu'à l'étape 1, donc l'ajout des têtus dans le code ne change rien quand il n'y en a pas.

### Têtus : comparaison avec ma prédiction

- Le bleu ne gagne jamais : **juste** (0 victoire bleue).
- Le blocage avec 95 bleus face aux 5 têtus rouges : **juste**, mais il est rare (8 parties sur 100).
- Environ la moitié de victoires rouges : **faux**. Le rouge gagne 92 fois sur 100, et plus vite (17,3 tours au lieu de 21,3).

**Pourquoi.** Le rouge passe de 57 victoires sans têtus à 92 avec. (On ne peut pas comparer les parties une à une : avec des têtus, les 5 premiers agents ne tirent pas leur couleur au hasard, donc pour une même graine la population de départ n'est plus la même.) Au début de la partie, la population est proche de 50/50 : quelques agents suffisent à faire pencher la majorité d'un côté.

### Mémoire : comparaison avec ma prédiction : juste

- **m = 1** ne converge jamais : la majorité sur un seul partenaire, c'est l'imitation de l'étape 2, et le nombre de rouges reste fixe.
- **m = 3** est la plus rapide (18,6 tours) ; **m = 30** est la plus lente (24,6 tours, jusqu'à 76).
- Une mémoire longue contient de vieilles rencontres qui ne reflètent plus la population actuelle : les agents réagissent en retard aux changements, ce qui ralentit la convergence. Mais il faut au moins quelques souvenirs pour que la majorité ait un effet boule de neige : avec un seul, il n'y en a plus.
- La couleur gagnante ne change presque pas avec m (57 ou 58 rouges) : avec les mêmes graines, la population de départ est la même, et c'est elle qui décide de la couleur.

## Impasses

**Impasse 1 : l'étape 1 se relançait pendant l'étape 2.** `etape2.py` importe la fonction `experience` de `etape1.py`, et Python exécute tout le fichier importé : l'étape 1 se relançait avant l'étape 2. Corrigé avec `if __name__ == '__main__':` dans `etape1.py`, pour que le bas du fichier ne s'exécute que si on lance directement `etape1.py`.