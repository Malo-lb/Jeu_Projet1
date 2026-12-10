"""Tests des règles de préparation. Lancer avec : python test_creation_defi.py"""
from creation_defi import *

def grille_vide(n):
    return [[None] * n for i in range(n)]

# --- Deux chats sur la même ligne / colonne ---
g = grille_vide(5)
g[2][1] = (0, "CHAT")
assert verifier_placement(g, 2, 4, (1, "CHAT")) != ""      # même ligne
assert verifier_placement(g, 4, 1, (1, "CHAT")) != ""      # même colonne
assert verifier_placement(g, 3, 3, (1, "CHAT")) == ""      # ailleurs : OK
assert verifier_placement(g, 2, 4, (1, "SOURIS")) == ""    # une souris : OK

# --- Idem pour les souris ---
g[0][0] = (2, "SOURIS")
assert verifier_placement(g, 0, 3, (3, "SOURIS")) != ""
assert verifier_placement(g, 3, 0, (3, "SOURIS")) != ""

# --- Chat et souris de même couleur adjacents (diagonale comprise) ---
g = grille_vide(5)
g[2][2] = (1, "CHAT")
assert verifier_placement(g, 3, 3, (1, "SOURIS")) != ""    # diagonale
assert verifier_placement(g, 2, 3, (1, "SOURIS")) != ""    # à côté
assert verifier_placement(g, 3, 3, (2, "SOURIS")) == ""    # autre couleur : OK
assert verifier_placement(g, 4, 4, (1, "SOURIS")) == ""    # pas adjacent : OK

# --- Une carte vide est toujours permise ---
assert verifier_placement(g, 2, 3, (1, "")) == ""

# --- Bords de la grille : pas d'erreur ---
assert verifier_placement(g, 0, 0, (1, "SOURIS")) == ""

# --- Grille complète du sujet (5 couleurs, couleurs numérotées 0 à 4) ---
R, O, V, J, B = 0, 1, 2, 3, 4
COUL = [[R,R,R,V,R],[O,O,O,V,R],[O,O,V,V,V],[B,J,J,J,B],[B,B,B,B,B]]
c, s, v = "CHAT", "SOURIS", ""
TYPES = [[c,v,v,v,s],[s,v,c,v,v],[v,v,s,v,c],[v,s,v,c,v],[v,c,v,s,v]]
g = [[(COUL[i][j], TYPES[i][j]) for j in range(5)] for i in range(5)]
assert verifier_grille(g, 5) == ""

# Mauvais nombre de cartes
g2 = [ligne[:] for ligne in g]
g2[0][1] = None
assert verifier_grille(g2, 5) != ""

# Un chat de trop sur une ligne
g3 = [ligne[:] for ligne in g]
g3[0][1] = (R, "CHAT")
assert verifier_grille(g3, 5) != ""

print("Tous les tests sont passés")