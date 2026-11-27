import fltk
from interface import *
from editeur import *


#---Programme principal--------------
if __name__ == "__main__":

    fltk.cree_fenetre(LARG, HAUT)
    #fltk.repere(50) # Affichage d'un repère

    background("gray")
    show_grid()
    show_card()
    show_card_images()

    etat = nouvel_etat()

    #show_card_grid("red", 2, 5, "CHAT") place un tampon chat
    
    while True:
        ev = fltk.attend_ev()
        typeEv = fltk.type_ev(ev)
        if typeEv == "Quitte":
            break
        elif typeEv == "ClicDroit":
            clic_droit(etat, fltk.abscisse(ev), fltk.ordonnee(ev))
        elif typeEv == "ClicGauche":
            clic_gauche(etat, fltk.abscisse(ev), fltk.ordonnee(ev))
        fltk.mise_a_jour()
    
    fltk.attend_fermeture()
    