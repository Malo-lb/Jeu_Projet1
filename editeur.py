import fltk
import moteur
from interface import *

# Types de cartes selon la colonne des piles (k = 0 : colonne la plus à droite)
TYPES_PILE = ["SOURIS", "CHAT", ""]


def nouvel_etat():
    #Grille vide, piles pleines (1 chat, 1 souris, TAILLE - 2 vides par couleur).
    #On crée une liste avec un dictionnaire par couleur.
    grille = [[None] * TAILLE for i in range(TAILLE)]
    stock = [{"": TAILLE - 2, "CHAT": 1, "SOURIS": 1} for c in range(TAILLE)]
    return {"grille": grille, "stock": stock, "selection": None,
            "case_selectionnee": None}   # (i, j) de la case choisie dans la grille


def pixel_vers_case(x, y):
    #Renvoie (i, j) de la case de la grille
    i = (y - Y_OFFSET) // TAILLE_CEL
    j = (x - X_OFFSET) // TAILLE_CEL
    if x >= X_OFFSET and y >= Y_OFFSET and i < TAILLE and j < TAILLE:
        return (i, j)
    return None


def pixel_vers_pile(x, y):
    #Renvoie (couleur, type) de la carte des piles sous le pixel, ou None.
    c = (y - Y_OFFSET) // TAILLE_CEL
    k = (LARG - X_OFFSET - x) // TAILLE_CEL
    if x < LARG - X_OFFSET and y >= Y_OFFSET and 0 <= k < 3 and c < TAILLE:
        return (c, TYPES_PILE[k])
    return None


def clic_sur_remove(x, y):
    #Renvoie True si le clic est sur le bouton REMOVE.
    return (LARG - (3*TAILLE_CEL + X_OFFSET) <= x <= LARG - X_OFFSET
            and Y_OFFSET + TAILLE*TAILLE_CEL <= y <= Y_OFFSET + (TAILLE+1)*TAILLE_CEL)


def clic_sur_neutre(x, y):
    #Renvoie True si le clic est sur le bouton de neutralisation (sous REMOVE).
    return (LARG - (3*TAILLE_CEL + X_OFFSET) <= x <= LARG - X_OFFSET
            and Y_OFFSET + (TAILLE+1)*TAILLE_CEL <= y <= Y_OFFSET + (TAILLE+2)*TAILLE_CEL)


def clic_sur_play(x, y):
    #Renvoie True si le clic est sur le bouton PLAY.
    return (X_OFFSET <= x <= X_OFFSET + 2*TAILLE_CEL
            and Y_OFFSET + (TAILLE+1)*TAILLE_CEL <= y <= Y_OFFSET + (TAILLE+2)*TAILLE_CEL)


def clic_droit(etat, x, y):
    #Clic droit sur la grille : sélectionne une carte ou une case neutralisée
    #(pour pouvoir la retirer ensuite avec REMOVE).
    case = pixel_vers_case(x, y)
    if case is not None:
        i, j = case
        if etat["grille"][i][j] is not None:
            etat["case_selectionnee"] = (i, j)
        return

    #Clic droit sur le bouton de neutralisation : on "prend" une case neutre.
    if clic_sur_neutre(x, y):
        etat["selection"] = NEUTRE
        return

    #Clic droit sur les piles : sélectionne une carte à poser.
    carte = pixel_vers_pile(x, y)
    if carte is not None:
        etat["selection"] = carte


def clic_gauche(etat, x, y):
    #Clic gauche sur REMOVE : retire la case sélectionnée dans la grille.
    if clic_sur_remove(x, y):
        if etat["case_selectionnee"] is not None:
            i, j = etat["case_selectionnee"]
            contenu = etat["grille"][i][j]
            if contenu != NEUTRE:
                c, type_carte = contenu
                etat["stock"][c][type_carte] += 1   # la carte revient dans le compteur
            etat["grille"][i][j] = None
            etat["case_selectionnee"] = None
            show_case_vide(i, j)
        return

    #Clic gauche sur la grille : pose ce qui a été sélectionné, sur une case vide.
    case = pixel_vers_case(x, y)
    if case is None or etat["selection"] is None:
        return
    i, j = case
    if etat["grille"][i][j] is not None:
        return   # case déjà occupée (carte ou case neutralisée)

    #Case neutre
    if etat["selection"] == NEUTRE:
        etat["grille"][i][j] = NEUTRE
        show_case_neutre(i, j)
        return

    #Carte des piles, s'il en reste
    c, type_carte = etat["selection"]
    if etat["stock"][c][type_carte] > 0:
        etat["grille"][i][j] = (c, type_carte)
        etat["stock"][c][type_carte] -= 1
        show_card_case(COULEURS[c], i, j, type_carte)

def creer_partie_depuis_grille(grille, vies):
    #Transforme la grille de l'éditeur en partie pour moteur.py.
    #Cases vides et neutralisées -> pas de carte (None).
    couleurs = []
    contenus = []
    for ligne in grille:
        ligne_couleurs = []
        ligne_contenus = []
        for case in ligne:
            if case is None or case == NEUTRE:
                ligne_couleurs.append(None)
                ligne_contenus.append(moteur.VIDE)
            else:
                c, type_carte = case
                ligne_couleurs.append(c)
                if type_carte == "CHAT":
                    ligne_contenus.append(moteur.CHAT)
                elif type_carte == "SOURIS":
                    ligne_contenus.append(moteur.SOURIS)
                else:
                    ligne_contenus.append(moteur.VIDE)
        couleurs.append(ligne_couleurs)
        contenus.append(ligne_contenus)
    return moteur.creer_partie(couleurs, contenus, vies)