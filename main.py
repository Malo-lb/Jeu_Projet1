import fltk
from interface import *
from editeur import *


#---Programme principal--------------
if __name__ == "__main__":

    fltk.cree_fenetre(LARG, HAUT)
    #fltk.repere(50) # Affichage d'un repère

    show_interface_editeur()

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
        elif typeEv == "Touche":
            if fltk.touche(ev) == "o":
                print(etat)
            elif fltk.touche(ev) == "s":
                show_interface_jeu(etat)
            elif fltk.touche(ev) == "r":
                etat = nouvel_etat()
                show_interface_editeur()     
        fltk.mise_a_jour()
    
    fltk.attend_fermeture()
    