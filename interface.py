import fltk

#--Couleurs--------------------
COULEURS = ["red", "blue", "green", "yellow", "orange", "purple", "pink", "brown", "cyan", "magenta", "lime", "white", "silver"]
#------------------------------

#--Constantes------------------
LARG = 1000 #Largeur de la fenêtre
HAUT = 800 #Hauteur de la fenêtre
TAILLE = 10 #Nombre de lignes et de colonnes de la grille
TAILLE_CEL = 50 #Taille d'une cellule en pixels
X_OFFSET = 70 # décallage gauche
Y_OFFSET = 50 # décallage droite
#------------------------------

#--Images----------------------
CHAT = "images/chat.png"
SOURIS = "images/souris.png"
#------------------------------

def case_to_pixel(i, j):
    x = X_OFFSET + j * TAILLE_CEL
    y = Y_OFFSET + i * TAILLE_CEL
    return (x, y)

def show_image(image_path, x, y):
    fltk.image(x, y, image_path, TAILLE_CEL, TAILLE_CEL, ancrage='nw')

def background(couleur):
    fltk.rectangle(0, 0, LARG, HAUT, couleur, couleur)

def show_grid():
    for i in range(TAILLE):
        for k in range(TAILLE):
            fltk.rectangle(X_OFFSET + k*TAILLE_CEL, Y_OFFSET + i*TAILLE_CEL, X_OFFSET + (k+1)*TAILLE_CEL, Y_OFFSET + (i+1)*TAILLE_CEL, couleur="black", remplissage="silver", epaisseur=2)

def show_card():
    for i in range(TAILLE):
        for k in range(3):
            fltk.rectangle(LARG - ((k+1)*TAILLE_CEL + X_OFFSET), Y_OFFSET + i*TAILLE_CEL, LARG - (k*TAILLE_CEL + X_OFFSET), Y_OFFSET + (i+1)*TAILLE_CEL, couleur="black", remplissage=COULEURS[i], epaisseur=2)

def show_card_images():
    for i in range(TAILLE):
                show_image(CHAT, LARG - (2*TAILLE_CEL + X_OFFSET), Y_OFFSET + i*TAILLE_CEL)
                show_image(SOURIS, LARG - (TAILLE_CEL + X_OFFSET), Y_OFFSET + i*TAILLE_CEL)

def show_delete_button():
    fltk.rectangle(LARG - (3*TAILLE_CEL + X_OFFSET), Y_OFFSET + TAILLE * TAILLE_CEL, LARG - X_OFFSET, Y_OFFSET + (TAILLE + 1) * TAILLE_CEL, couleur="black", remplissage="silver", epaisseur=2)
    fltk.texte(LARG - (1.5*TAILLE_CEL + X_OFFSET), Y_OFFSET + (TAILLE + 0.6) * TAILLE_CEL, "REMOVE", couleur="black", taille=20, ancrage='center')

def show_play_button():
    fltk.rectangle(X_OFFSET, Y_OFFSET + (TAILLE + 1) * TAILLE_CEL, X_OFFSET + 2 * TAILLE_CEL, Y_OFFSET + (TAILLE + 2) * TAILLE_CEL, couleur="black", remplissage="silver", epaisseur=2)
    fltk.texte(X_OFFSET + TAILLE_CEL, Y_OFFSET + (TAILLE + 1.6) * TAILLE_CEL, "PLAY", couleur="black", taille=20, ancrage='center')

def show_interface_editeur():
    background("gray")
    show_grid()
    show_card()
    show_card_images()
    show_delete_button()
    show_play_button()

def show_case_vide(i, j):
    x, y = case_to_pixel(i, j)
    fltk.rectangle(x, y, x + TAILLE_CEL, y + TAILLE_CEL, couleur="black", remplissage="silver", epaisseur=2)

def show_card_case(couleur, i, j, carte=""):
    x, y = case_to_pixel(i, j)
    fltk.rectangle(x, y, x + TAILLE_CEL, y + TAILLE_CEL, couleur="black", remplissage=couleur, epaisseur=2)
    if carte == "CHAT":
        show_image(CHAT, x, y)
    elif carte == "SOURIS":
        show_image(SOURIS, x, y)

def show_grid_jeu(etat):
    for i in range(TAILLE):
        for j in range(TAILLE):
            carte = etat["grille"][i][j]
            if not carte is None:
                c = carte[0]
                show_card_case(COULEURS[c], i, j, "")

def show_interface_jeu(etat):
    background("gray")
    show_grid_jeu(etat)
    show_card()
    show_card_images()

def show_message(texte):
    #Affiche un message (par exemple une règle du jeu non respectée) en bas de la fenêtre.
    #On efface d'abord l'ancien message en redessinant le fond.
    fltk.rectangle(0, HAUT - 100, LARG, HAUT - 40, couleur="gray", remplissage="gray")
    if texte != "":
        fltk.texte(LARG // 2, HAUT - 70, texte, couleur="red", taille=18, ancrage='center')