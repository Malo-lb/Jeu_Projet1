def type_en(grille, i, j):
    """Renvoie le type de la carte en (i, j), ou None s'il n'y a pas
    de carte (case vide ou en dehors de la grille)."""
    if i < 0 or i >= len(grille) or j < 0 or j >= len(grille[0]):
        return None
    if grille[i][j] is None:
        return None
    return grille[i][j][1]


def couleur_en(grille, i, j):
    """Renvoie la couleur de la carte en (i, j), ou None s'il n'y a
    pas de carte."""
    if i < 0 or i >= len(grille) or j < 0 or j >= len(grille[0]):
        return None
    if grille[i][j] is None:
        return None
    return grille[i][j][0]


def verifier_placement(grille, i, j, carte):
    """Vérifie qu'on peut avoir la carte (couleur, type_carte) en (i, j).
    Renvoie "" si c'est permis, sinon un message qui explique pourquoi.
    (La case (i, j) elle-même est ignorée dans les comparaisons.)"""
    couleur, type_carte = carte

    # Une carte vide ne peut jamais enfreindre les règles
    if type_carte != "CHAT" and type_carte != "SOURIS":
        return ""

    # Règles 2 et 3 : même ligne
    for k in range(len(grille[0])):
        if k != j and type_en(grille, i, k) == type_carte:
            return "Deux " + type_carte.lower() + "s sur la même ligne : interdit"
    # Règles 2 et 3 : même colonne
    for k in range(len(grille)):
        if k != i and type_en(grille, k, j) == type_carte:
            return "Deux " + type_carte.lower() + "s sur la même colonne : interdit"

    # Règle 4 : le chat et la souris de la même couleur ne se touchent pas
    if type_carte == "CHAT":
        autre = "SOURIS"
    else:
        autre = "CHAT"
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            if di != 0 or dj != 0:
                if (type_en(grille, i + di, j + dj) == autre
                        and couleur_en(grille, i + di, j + dj) == couleur):
                    return "Un chat et une souris de la même couleur ne peuvent pas se toucher"
    return ""


def verifier_grille(grille, nb_couleurs):
    """Vérifie toute la grille avant de lancer la partie.
    Renvoie "" si elle est valide, sinon un message d'erreur."""
    # Règle 1 : nombre de cartes
    nb_cartes = 0
    for ligne in grille:
        for case in ligne:
            if case is not None:
                nb_cartes += 1
    if nb_cartes != nb_couleurs ** 2:
        return ("Il faut " + str(nb_couleurs ** 2) + " cartes ("
                + str(nb_cartes) + " posées)")

    # Règles 2, 3 et 4 : on revérifie chaque carte
    for i in range(len(grille)):
        for j in range(len(grille[0])):
            if grille[i][j] is not None:
                message = verifier_placement(grille, i, j, grille[i][j])
                if message != "":
                    return message
    return ""