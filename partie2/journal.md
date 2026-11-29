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