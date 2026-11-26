import fltk
from interface import *


#---Programme principal--------------
if __name__ == "__main__":

    fltk.cree_fenetre(LARG, HAUT)
    #fltk.repere(50) # Affichage d'un repère

    background("gray")
    show_grid()
    show_card()
    show_card_images()

    show_card_grid("red", 2, 5, "CHAT")
    
    while True:
        ev = fltk.attend_ev()
        typeEv = fltk.type_ev(ev)
        if typeEv == "Quitte":
            break
        fltk.mise_a_jour()
    
    fltk.attend_fermeture()
    