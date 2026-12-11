import fltk
import moteur
from interface import *
from editeur import *
from creation_defi import verifier_grille

#---Programme principal--------------
if __name__ == "__main__":

    fltk.cree_fenetre(LARG, HAUT)
    #fltk.repere(50) # Affichage d'un repère

    show_interface_editeur()

    etat = nouvel_etat()
    en_jeu = False   # passe à True après un clic sur PLAY (pas de retour possible)
    partie = None    # partie de moteur.py, créée au clic sur PLAY

    while True:
        ev = fltk.attend_ev()
        typeEv = fltk.type_ev(ev)
        if typeEv == "Quitte":
            break

        if not en_jeu:
            #---Phase éditeur (joueur 1)---
            if typeEv == "ClicDroit":
                clic_droit(etat, fltk.abscisse(ev), fltk.ordonnee(ev))
            elif typeEv == "ClicGauche":
                x, y = fltk.abscisse(ev), fltk.ordonnee(ev)
                if clic_sur_play(x, y):
                    partie = creer_partie_depuis_grille(etat["grille"], VIES_DEPART)
                    show_interface_jeu(etat)
                    show_tour_joueur2()
                    show_vies_points(partie["vies"], moteur.points(partie))
                    en_jeu = True
                else:
                    clic_gauche(etat, x, y)
            elif typeEv == "Touche" and fltk.touche(ev) == "r":
                etat = nouvel_etat()
                show_interface_editeur()
        else:
            #---Phase jeu (joueur 2)---
            if typeEv == "ClicGauche":
                case = pixel_vers_case(fltk.abscisse(ev), fltk.ordonnee(ev))
                if case is not None:
                    i, j = case
                    # Retourne la carte : -1 vie (False si le coup est impossible)
                    if moteur.retourner_sans_annonce(partie, i, j):
                        c, type_carte = etat["grille"][i][j]
                        show_card_case(COULEURS[c], i, j, type_carte)   # montre ce qu'il y a dessous
                        show_vies_points(partie["vies"], moteur.points(partie))
        fltk.mise_a_jour()

    fltk.attend_fermeture()