import moteur
from interface import COULEURS

def partie_depuis_editeur(etat, vies):
    """Transforme la grille de l'éditeur en partie pour le moteur."""
    noms = {"CHAT": moteur.CHAT, "SOURIS": moteur.SOURIS, "": moteur.VIDE}
    couleurs = []
    contenus = []
    for ligne in etat["grille"]:
        ligne_couleurs = []
        ligne_contenus = []
        for case in ligne:
            if case is None:
                ligne_couleurs.append(None)
                ligne_contenus.append(None)
            else:
                indice, type_carte = case
                ligne_couleurs.append(COULEURS[indice])
                ligne_contenus.append(noms[type_carte])
        couleurs.append(ligne_couleurs)
        contenus.append(ligne_contenus)
    return moteur.creer_partie(couleurs, contenus, vies)