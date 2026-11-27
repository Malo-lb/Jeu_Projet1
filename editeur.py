import fltk
from interface import *

# Types de cartes selon la colonne des piles (k = 0 : colonne la plus à droite)
TYPES_PILE = ["SOURIS", "CHAT", ""]


def nouvel_etat():
    #Grille vide, piles pleines (1 chat, 1 souris, TAILLE - 2 vides par couleur).
    #On crée une liste avec un dictionnaire par couleur.
    grille = [[None] * TAILLE for i in range(TAILLE)]
    stock = [{"": TAILLE - 2, "CHAT": 1, "SOURIS": 1} for c in range(TAILLE)]
    return {"grille": grille, "stock": stock, "selection": None}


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


def clic_droit(etat, x, y):
    #Sélectionne une carte dans les piles.
    carte = pixel_vers_pile(x, y)
    if carte is not None:
        etat["selection"] = carte


def clic_gauche(etat, x, y):
    #Pose la carte sélectionnée sur la case, s'il en reste dans la pile.
    case = pixel_vers_case(x, y)
    if case is None or etat["selection"] is None:
        return
    i, j = case
    c, type_carte = etat["selection"]
    if etat["grille"][i][j] is None and etat["stock"][c][type_carte] > 0:
        etat["grille"][i][j] = (c, type_carte)
        etat["stock"][c][type_carte] -= 1
        show_card_case(COULEURS[c], i, j, type_carte)
