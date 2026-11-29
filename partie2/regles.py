#regles de mis à jour de t_shirt
#une regle=une fonction (memoire,couleur act)->nouvelle couleur
#memoire=liste de triplets(ma couleur, couleur du partenaire, mon gain)

def majorite_simple(memoire, couleur):
    nb_rouge = 0
    nb_bleu = 0
    for (ma_couleur, couleur_partenaire, gain) in memoire:
        if couleur_partenaire =='R' :
            nb_rouge +=1
        else:
            nb_bleu +=1
    if nb_rouge > nb_bleu :
        return 'R'
    if nb_bleu > nb_rouge :
        return 'B'
    return couleur #egalité ou mem vide 

#plus forte recompense cumulée:prendre la couleur qui m'a le plus rapporté
def recompense_cumulee(memoire, couleur):
    total_rouge = 0       
    total_bleu = 0        
    for (ma_couleur, couleur_partenaire, gain) in memoire:
        if ma_couleur == 'R':
            total_rouge += gain
        else:
            total_bleu += gain
    if total_rouge > total_bleu:
        return 'R'
    if total_bleu > total_rouge:
        return 'B'
    return couleur   

#dict des regles
REGLES_COURS = {
    'MAJORITE': majorite_simple,
    'RECOMPENSE': recompense_cumulee,
}

  