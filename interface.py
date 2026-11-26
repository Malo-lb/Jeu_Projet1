import fltk

#--Couleurs--------------------
COULEURS = ["red", "blue", "green", "yellow", "orange", "purple", "pink", "brown", "cyan", "magenta", "lime", "white", "silver"]
#------------------------------

#--Constantes------------------
LARG = 900 #Largeur de la fenêtre
HAUT = 700 #Hauteur de la fenêtre
TAILLE = 10 #Nombre de lignes et de colonnes de la grille
TAILLE_CEL = 50 #Taille d'une cellule en pixels
X_OFFSET = 70 # décallage gauche - min 30 pour afficher les références
Y_OFFSET = 50 # décallage droite - min 30
#------------------------------

#--Images----------------------
CHAT = "images/chat.png"
SOURIS = "images/souris.png"
#------------------------------


def show_image(image_path, x, y, taille):
    fltk.image(x, y, image_path, taille, taille, ancrage='nw')

def show_grid(nb_cel, taille_cel, x_offset, y_offset):
    for i in range(nb_cel):
        for k in range(nb_cel):
            fltk.rectangle(x_offset + k*taille_cel, y_offset + i*taille_cel, x_offset + (k+1)*taille_cel, y_offset + (i+1)*taille_cel, couleur="black", remplissage="silver", epaisseur=2)

def show_card(nb_couleur, taille_cel, x_offset, y_offset, largeur):
    for i in range(nb_couleur) :
        for k in range(3):
            fltk.rectangle(largeur - ((k+1)*taille_cel + x_offset), y_offset + i*taille_cel, largeur - (k*taille_cel + x_offset), y_offset + (i+1)*taille_cel, couleur="black", remplissage=COULEURS[i], epaisseur=2)

def background(LARG, HAUT, couleur):
    fltk.rectangle(0, 0, LARG, HAUT, couleur, couleur)