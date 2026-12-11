CHAT = "chat"
SOURIS = "souris"
VIDE = "vide"

EN_COURS = "en_cours"
GAGNE = "gagne"
PERDU = "perdu"


def creer_partie(couleurs, contenus, vies):
    """Crée une partie à partir des deux grilles et du nombre de vies."""
    retournees = []
    for ligne in range(len(couleurs)):
        retournees.append([False] * len(couleurs[0]))
    return {
        "couleurs": couleurs,
        "contenus": contenus,
        "retournees": retournees,
        "vies": vies,
    }


def position_valide(partie, ligne, colonne):
    """Renvoie True s'il y a une carte à cette position."""
    if not (0 <= ligne < len(partie["couleurs"])
            and 0 <= colonne < len(partie["couleurs"][0])):
        return False
    return partie["couleurs"][ligne][colonne] is not None

def compter(partie, animal, seulement_retournes):
    """Compte les cartes cachant cet animal (CHAT ou SOURIS).
    Si seulement_retournes vaut True, ne compte que les cartes retournées."""
    nombre = 0
    for ligne in range(len(partie["contenus"])):
        for colonne in range(len(partie["contenus"][0])):
            if partie["contenus"][ligne][colonne] == animal:
                if partie["retournees"][ligne][colonne] or not seulement_retournes:
                    nombre += 1
    return nombre


def reveler_depart(partie, pos_chat, pos_souris):
    """Le joueur qui propose le défi retourne un chat et une souris.
    Renvoie True si c'est correct, False sinon (rien n'est modifié)."""
    l_chat, c_chat = pos_chat
    l_souris, c_souris = pos_souris
    if not (position_valide(partie, l_chat, c_chat)
            and position_valide(partie, l_souris, c_souris)):
        return False
    if partie["contenus"][l_chat][c_chat] != CHAT:
        return False
    if partie["contenus"][l_souris][c_souris] != SOURIS:
        return False
    partie["retournees"][l_chat][c_chat] = True
    partie["retournees"][l_souris][c_souris] = True
    return True


def etat_defi(partie):
    """Renvoie EN_COURS, GAGNE ou PERDU."""
    if partie["vies"] <= 0:
        return PERDU
    tous_chats = compter(partie, CHAT, True) == compter(partie, CHAT, False)
    toutes_souris = compter(partie, SOURIS, True) == compter(partie, SOURIS, False)
    if tous_chats and toutes_souris:
        return GAGNE
    return EN_COURS


def retourner_carte(partie, ligne, colonne, annonce):
    """L'équipe désigne une carte et annonce CHAT, SOURIS ou VIDE.
    La carte est retournée. Si l'annonce est fausse, une vie est perdue.

    Renvoie "correct", "erreur", ou "impossible" si le coup n'est pas
    permis (défi fini, case hors grille ou carte déjà retournée)."""
    if etat_defi(partie) != EN_COURS:
        return "impossible"
    if not position_valide(partie, ligne, colonne):
        return "impossible"
    if partie["retournees"][ligne][colonne]:
        return "impossible"

    partie["retournees"][ligne][colonne] = True
    if partie["contenus"][ligne][colonne] == annonce:
        return "correct"
    partie["vies"] -= 1
    return "erreur"

def retourner_sans_annonce(partie, ligne, colonne):
    """Le joueur 2 retourne une carte : chaque carte retournée coûte une vie.
    Renvoie True si la carte a été retournée, False si le coup est impossible
    (plus de vies, case sans carte ou carte déjà retournée)."""
    if partie["vies"] <= 0:
        return False
    if not position_valide(partie, ligne, colonne):
        return False
    if partie["retournees"][ligne][colonne]:
        return False
    partie["retournees"][ligne][colonne] = True
    partie["vies"] -= 1
    return True

def points(partie):
    """1 point par chat ou souris retourné."""
    return compter(partie, CHAT, True) + compter(partie, SOURIS, True)
