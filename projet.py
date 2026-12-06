"""
-----------------------------------------------------------------------------
Mouchel_JailletMerienne.py : projet « système de vote », groupe IMA-2

Pierre-Noe Mouchel <Pierre-Noe.Mouchel@etu.univ-grenoble-alpes.fr>
Paulin Jaillet Merienne <Paulin.Jaillet-Merienne@etu.univ-grenoble-alpes.fr>
-----------------------------------------------------------------------------
"""

from random import choice, randint, random
from random import sample
import matplotlib.pyplot as plt
from termcolor import colored
from pyfiglet import Figlet

#================ Fonts =============#
# Permet de gérer les polices d'ecriture pour le texte ASCII et les 
# couleurs de texte plus facilement en ne changeans qu'une simple variable

# Infos autres librairies : 

# Termcolor fonction avec colored("texte", (r,g,b), attrs=[attributs]) pour 
# changer la couleur du texte, r,g,b sont des entiers entre 0 et 255 et 
# attributs uneliste d'attributs comme 'bold', 'underline', 
# 'reverse', 'blink' et 'dark'

# Pyfiglet fonction avec Figlet(font="nom_de_la_police") pour changer la police
# d'ecriture du texte ASCII, nom_de_la_police est une chaine de caractere 
# correspondant au nom de la police

# Installation : 
# pip install termcolor 
# pip install matplotlib
# pip install pyfiglet
#=================================================================#

font_header = "big"
font_infos = "slant"

header_col = (0, 221, 202) # bleu
winner_col = (42, 211, 45) # vert
looser_col = (92, 125, 255) # bleu clair pastel
info_col = (255, 240, 59) # jaune
input_col = (255, 142, 79) # orange
error_col = (255, 62, 47) # rouge
ascii_col = (255, 89, 153) # rose foncé

#=================================================================#
#                       Les candidats
#=================================================================#

def lireUnCandidat(cands):
    """Demande un nom de candidat a l'utilisateur
    Args:
        cands (list): liste des noms des candidats 

    Returns:
        str : candidat entre par l'utilisateur
    """
    c = input(colored("Entrez un candidat: ", input_col, attrs=["bold"]))

    while c in cands or c == "":
        print(colored("(!) ERROR 02: Candidat déjà existant ou nom vide.", error_col, attrs=["bold", "italic", "underline"]))
        c = input(colored("Entrez un candidat: ", input_col, attrs=["bold"]))

    return c

def lireListeCandidats(n):
    """Creer une liste de candidats en demandant les noms a l'utlisateur
    Args:
        n (int) : nombre de candidats 

    Returns:
        list : liste des noms des candidats
    """
    cands = []

    for _ in range(n):      #on demande n candidats a l'utilisateur
        c = lireUnCandidat(cands)
        cands.append(c)

    return cands

#=================================================================#
#                           Les votants
#=================================================================#

def melanger(liste):
    """Melange la liste entree en parametre
    Args:
        liste (list) : liste a melanger

    Returns:
        list : liste melangee
    """
    for i in range(len(liste)):
        ind = randint(0, len(liste) - 1)#on genere un indice aleatoire
        liste[i], liste[ind] = liste[ind], liste[i]#on echange l'element actuel
    #avec celui de l'indice aleatoire genere ce qui permet de melanger la liste

    return liste

def GenererUnVotant(n):
    """Cree aleatoirement un vote pour un votant
    Args:
        n (int) : nombre de candidats 

    Returns:
        list : liste d'indice des candidats classes par ordre de preference
    """
    vote = []

    for i in range(n):
        vote.append(i)      #on genere une liste avec les indices des candidats
                             #dans l'ordre croissant

    melanger(vote)      #puis on la melange pour generer un vote aleatoire
    return vote

def GenererListeVotant(nc, nv):
    """Genere une liste de votes en utlisant la fonction GenererUnVotant()
    Args:
        nc (int) : nombre de candidats par bulletins
        nv (int) : nombre de  votants

    Returns:
        list : liste de votes
    """
    votes = []

    for _ in range(nv):
        vote = GenererUnVotant(nc)      #on genere un vote pour chaque votant
                                        #et on l'ajoute a la liste des votes
        votes.append(vote)

    return votes

votes_test = GenererListeVotant(5, 5)

#=================================================================#
#                        Premiers test
#=================================================================#

def affichePrefs(prefs, cands, v):
    """Affiche les candidats dans l'ordre du votant v
    Args:
        prefs (list) : liste des votes
        cands (list) : liste des candidats
        v (int) : indice du votant

    Returns:
        None
    """
    candidats = ""

    for i in range(len(prefs)):
        if i > 0:
            candidats += " ; " + cands[prefs[i]]  #on ajoute le nom des 
            #candidats à la chaine de caractere 
        else:
            candidats += cands[prefs[i]]     #sauf si c'est le premier candidat
            #auquel cas on ne met pas de point virgule devant

    print(colored(f"Prefs du votant {v} : {candidats}", info_col))


def main1_3():
    """Genere la liste de votant et les votes de chaque votant, affiche l'ordre
      de preference des candidats pour chaque votant entre par l'utilisateur
    Args:
        None
    
    Returns:
        None
    """
    nv = int(input(colored("Entrez le nombre de votants: ", input_col)))
    nc = int(input(colored("Entrez le nombre de candidats: ", input_col)))

    cands = lireListeCandidats(nc)      #on demande la liste des candidats
    prefs = GenererListeVotant(nc, nv)      #et on genere la liste des votes
    v = int(input(colored("Entrez un numero de votant: ", input_col)))

    while 0 <= v < nv:
        affichePrefs(prefs[v], cands, v)
        v = int(input(colored("Entrez un numero de votant: ", input_col)))

#=================================================================#
#       Scrutin Majoritaire à 1 tour
#=================================================================#

def compterVoix(prefs):
    """Compte les voix pour chaque candidat.

    Args:
        prefs (list): Liste des préférences des électeurs.

    Returns:
        list: Liste du nombre de voix pour chaque candidat.
    """
    voix = [0] * len(prefs[0]) 

    for i in range(len(prefs)):
        voix[prefs[i][0]] += 1 # Compter les voix pour chaque candidat

    return voix

def gagnant(voix):
    """Trouve les candidats ayant le plus de voix.

    Args:
        voix (list): Liste du nombre de voix pour chaque candidat.

    Returns:
        list: Liste des indices des candidats gagnants.
    """
    max_voix = voix[0]
    id_gagnants = []
    
    for i in range(len(voix)): 
        if voix[i] > max_voix: 
            max_voix = voix[i] # Mettre à jour le maximum de voix
            id_gagnants = [i] # Réinitialiser la liste des gagnants avec le 
                                #nouvel indice
        elif voix[i] == max_voix:
            id_gagnants.append(i) # Ajouter l'indice du candidat à la liste
                                    #des gagnants en cas d'égalité

    return id_gagnants

def scrutinMaj1Tour(prefs, candidats):
    """Afiche et calclule le gagnant du scrutin majoritaire à un tour.

    Args:
        prefs (list): liste des préférences des électeurs
        candidats (list): liste des candidats

    Returns: None
    """
    voix = compterVoix(prefs)
    id_gagnants = gagnant(voix)
    
    if len(id_gagnants) == 1: # Si un candidat a le plus de voix, il gagne
        print(colored(f"Gagnant : {candidats[id_gagnants[0]]} avec {voix[id_gagnants[0]]} voix.", winner_col)) 
        # Afficher le gagnant et le nombre de voix qu'il a obtenu
    else:
        name_gagnants = ""
        for i in id_gagnants:
            name_gagnants += candidats[i] + ", " 
            # Créer une chaîne de caractères avec les noms des candidats à égalité
            
        print(colored(f"Les candidats suivants sont à égalité : {name_gagnants[:-2]} avec {voix[id_gagnants[0]]} voix chacun.", winner_col))
        #Afficher les candidats à égalité et le nombre de voix qu'ils ont
        # name_gagnants[:-2] est utilisé pour supprimer la dernière virgule
        #  et l'espace de la chaîne de caractères

#=================================================================#
#       Scrutin Majoritaire à 2 tours
#=================================================================#

def qualifsInd(qualifs, candidats):
    """Creer la liste des indices des candidats qualifies
    Args:
        qualifs (list): Liste des indices des candidats qualifiés.
        candidats (list): Liste des candidats.


    Returns:
        list: liste des indices des qualifies
    """   
    qualifs_ind = []

    for e in qualifs:
        for i in range(len(candidats)):
            if candidats[i] == e: # Si le candidat correspond à l'un des 
                #candidats qualifiés, on ajoute son indice à
                # la liste des indices des qualifiés
                qualifs_ind.append(i)

    return qualifs_ind

def compterVoixSel(prefs, qualifies, candidats):
    """Compte les voix pour les candidats qualifiés.
    Args:
        prefs (list): Liste des préférences des électeurs.
        qualifies (list): Liste des candidats qualifiés.

    Returns:
        list: Liste du nombre de voix pour chaque candidat.
    """
    voix = [0] * len(candidats)
    qualifs_ind = qualifsInd(qualifies, candidats)      
    #on recupere les indices des qualifies car qualifies est une liste de nom
    # et on a besoin des indices pour récuperer les votes des candidats

    for i in range(len(prefs)):
        j = 0
        while prefs[i][j] not in qualifs_ind:
            j += 1 
    #On parcourt les préférences du votant jusqu'à trouver un candidat qualifié
        voix[prefs[i][j]] += 1 
        # On incrémente le nombre de voix pour le candidat qualifié trouvé


    voix_ter = []
    for i in range(len(voix)):
        if i in qualifs_ind: # On ne garde que les voix des candidats qualifiés
            voix_ter.append(voix[i]) 

    return voix_ter

def deuxPremiers(prefs):
    """Calcule les indices des deux candidats ayant le plus de voix.

    Args:
        prefs (list): _description_

    Returns:
        premier (int), second (int): Indices des deux premiers candidats
    """
    voix = compterVoix(prefs)
    
    premier = 0
    second = 1
    
    if voix[1] > voix[0] or (voix[1] == voix[0]): 
        # Si le deuxième candidat a plus de voix que le premier
        #  on échange les indices pour que "premier" soit toujours 
        # l'indice du candidat avec le plus de voix
        premier = 1
        second = 0
        
    for i in range(2, len(voix)):
        if voix[i] >= voix[premier]: # Si le candidat actuel a plus de voix que
            #le candidat actuellement considéré comme premier, on met à jour 
            # les indices pour que "premier" soit l'indice du candidat avec 
            # le plus de voix et "second" soit l'indice du candidat avec 
            # le deuxième plus de voix
            second = premier
            premier = i # Remplacer l'indice du candidat avec le plus de 
            #voix par l'indice du candidat actuel
        elif voix[i] >= voix[second]:
            second = i # Remplacer l'indice du candidat avec le deuxième 
            #plus de voix par l'indice du candidat actuel si le candidat 
            # actuel a plus de voix que le candidat actuellement c
            # onsidéré comme second
            
    return premier, second

def scrutinMaj2Tours(prefs, candidats):
    """
    Organise un scrutin majoritaire à 2 tours :
    1. Premier tour et sélection des 2 meilleurs.
    2. Deuxième tour entre les 2 qualifiés et affichage du vainqueur.
    
    Args:
        prefs (list): Liste des préférences des électeurs.
        candidats (list): Liste des candidats.
    
    Returns: None
    """
    voix_t1 = compterVoix(prefs)
    c1, c2 = deuxPremiers(prefs) 
# Obtenir les indices des deux candidats ayant le plus de voix au premier tour
    
    print(colored(f"1er tour : Qualifiés -> {candidats[c1]} ({voix_t1[c1]} voix) et {candidats[c2]} ({voix_t1[c2]} voix)", info_col))
    
    qualif = [candidats[c1], candidats[c2]] 
    # Créer une liste des candidats qualifiés pour le deuxième tour

    voix_t2 = compterVoixSel(prefs, qualif, candidats)
    if voix_t2[0] >= voix_t2[1]:
        # gagnant_finale correspond à l'indice du candidat qualifié 
        # ayant le plus de voix au deuxième tour
        gagnant_final = 0 # Si le premier candidat qualifié a plus 
        #ou autant de voix que le second, il est déclaré gagnant
    else:
        gagnant_final = 1 
        # Sinon, le second candidat qualifié est déclaré gagnant
        
    print(colored(f"Gagnant du 2nd tour: {candidats[gagnant_final]} avec {voix_t2[gagnant_final]} voix", winner_col))

    return candidats[gagnant_final]

#=================================================================#
#                      Vote Alternatif
#=================================================================#

def minimum(liste):
    """Renvoie l'indice du minimum de la liste
    Args:
        liste (list) : liste dont le minimum est a determiner

    Returns:
        (int) : indice du minimum de la liste
    """
    min_i = 0

    for i in range(len(liste)):
        if liste[i] < liste[min_i]:
            min_i = i

    return min_i

def perdant(voix):
    """Determine le candidat avec le moins de voix
    Args:
        voix (list) : liste des preferences de chaque votant

    Returns:
        int : indice du candidat qui est classé le moins de fois 
        premier par les votants
    """
    min_i = minimum(voix) #on recupere l'indice du minimum de la liste des voix
    minis = []

    for i in range(len(voix)):
        if voix[i] == voix[min_i]:
            minis.append(i)    
    #si il y a plusieurs candidats avec le meme nombre de voix minimum 
    #on les ajoute a la liste des perdants

    return minis[0]


def voteAlternatif(prefs, candidats, disp):
    """Oragnise un vote selon la methode de vote alternatif
    Args:
        prefs (list): Liste des préférences des électeurs.
        candidats (list): Liste des candidats
        disp (bool): Booleen indiquant si le programme affiche les etapes
    Returns:
        str : Nom du candidat gagnant.
    """
    qualifs = []
    for e in candidats:
        qualifs.append(e)   #tout les candidats sont qualifies au debut

    while len(qualifs) > 1:
        voix = compterVoixSel(prefs, qualifs, candidats)
        i_per = perdant(voix)#on recupere l'indice du perdant de ce tour
        if disp:
            print(colored(f"{qualifs[i_per]} est éliminé avec {voix[i_per]} voix", looser_col, attrs=["italic"]))
        qualifs.pop(i_per)      #on elimine le perdant à chaque iteration

    print(colored(f"le gagnant est {qualifs[0]}", winner_col, attrs=["bold", "underline"]))     
    #le gagnant est le dernier candidat restant

    return qualifs[0]

#=================================================================#
#                     Methode de Borda
#=================================================================#

def compterPoints(prefs):
    """Compte les voix pour les candidats selon la methode de Borda.
    Args:
        prefs (list): Liste des préférences des électeurs.

    Returns:
        list: Liste du nombre de voix pour chaque candidat.
    """
    voix = [0] * len(prefs[0])

    for vote in prefs:
        for i in range(len(vote)):
            voix[vote[i]] += len(vote) - i      
            #on attribue des points aux candidats en 
            #fonction de leur position dans le vote

    return voix


def voteBorda(prefs, candidats):
    """Annonce le gagnant du vote selon la methode de Borda
    Args:
        prefs (list): Liste des préférences des électeurs.
        candidats (list): Liste des candidats.

    Returns:
        str: Gagnant du vote.
    """
    voix = compterPoints(prefs)     
    #on recupere le nombre de points de chaque candidat 
    gagnant = 0

    for i in range(len(voix)):
        if voix[i] > voix[gagnant]:
            gagnant = i#on recupere l'indice du candidat avec le plus de points
    print(colored(f"le gagnant est {candidats[gagnant]} avec {voix[gagnant]} voix", winner_col, attrs=["bold", "underline"]))

    for i in range(len(voix)):      
        if i != gagnant: 
            print(colored(f"le candidat {candidats[i]} a recu {voix[i]} votes", info_col))
        #pour tout les autres candidats on affiche le nombre de voix qu'ils ont

    return candidats[gagnant]

#=================================================================#
#                       Analyse des Resultats
#=================================================================#

def candidatsDictionnaryMaker(cands):
    """Crée un dictionnaire contenant le nom de tous les candidats et nul ou blanc en clé

    Args:
        cands (list): Liste des candidats officiels
        bulls (list): Liste des bulletins

    Returns:
        dictionnary: Dictionnaire des choix possible assigné à une valeur 0 (nom:voix)
    """
    votes = {"blanc":0, "nul":0} # Initialisation des cas particuliers
    for i in range(len(cands)):
            votes[cands[i]] = 0 
            # Initialisation des candidats officiels avec 0 voix
    return votes

def compterBulletins(cands, bulls):
    """Compte les voix et les assignent à la bonne clé

    Args:
        cands (list): Liste des candidats officiels
        bulls (list): Liste des bulletins

    Returns:
        dict: Dictionnaire des résultats (nom:voix)
    """
    votes = candidatsDictionnaryMaker(cands)
    for i in bulls: # Parcours de chaque bulletin pour compter les voix
        if i in cands:
            votes[i] += 1 
            # Incrémenter le nombre de voix pour le candidat 
            # correspondant au bulletin
        elif i == "":
            votes["blanc"] += 1 # Incrémenter le nombre de
                                # voix pour le vote blanc
        else:
            votes["nul"] += 1 # Incrémenter le nombre de voix pour le vote nul
    return votes

def cleanedDictionnary(votes):
    """Enleve les les élements {blanc} et {nul}

    Args:
        votes (dictionnary): Dictionnaire des résultats (nom:voix)

    Returns:
        liste: Nombres de voix sans répétitions
    """
    liste_voix = []
     # Liste pour stocker les scores uniques (nombre de voix) des candidats
    liste_voix_count = [] 
    # Liste pour stocker le nombre de voix correspondant à chaque score unique
    for i in votes:
            if i != "blanc" and i != "nul": 
                #pour ne conserver que les candidats officiels
                liste_voix_count.append(votes[i]) 
                # On ajoute le nombre de voix du candidat à la liste des scores
                if votes[i] not in liste_voix:
                    liste_voix.append(votes[i]) 
                    # On ajoute le score unique à la liste des scores
                    #  si ce score n'est pas déjà présent
    return liste_voix, liste_voix_count

def sortVotesDictionnary(votes):
    """Affiche les résultats du vote en triant les candidats par nombre
      de voix décroissant.

    Args:
        votes (dictionnary): Dictionnaire des résultats (nom:voix)
    """
    print(colored("Statistiques de l'électorat :", header_col, attrs=["bold", "underline"]))
    liste_voix, liste_voix_count = cleanedDictionnary(votes)
    liste_voix = bubble_sort(liste_voix)

    rang = 1
    for i in range(len(liste_voix)):
        score = liste_voix[i] 
        # Score actuel (nombre de voix) pour le candidat à ce rang
        count = 0  
        nb_egalites = 0

        for candidat in votes:
            if votes[candidat] == score and candidat != "blanc" and candidat != "nul": 
                # On parcourt tous les candidats pour trouver ceux ayant le 
                # score actuel et on ignore les votes blancs et nuls
                nb_egalites += 1 
                # On compte le nombre de candidats ayant le même score 
                # pour gérer les égalités
                if count > 0:
                    print(colored(f"- {candidat} {score} ({score/sum(liste_voix_count)*100:.1f} %)", info_col)) 
                    # On affiche les candidats à égalité avec le même score
                else:
                    count += 1
                    print(colored(f"{rang} {candidat} {score} ({score/sum(liste_voix_count)*100:.1f} %)", info_col)) 
                    # On affiche le premier candidat à ce rang avec son rang, 
                    # son nom, son score et le pourcentage de voix qu'il a recu

        # Avance le rang du nombre de candidats affichés à ce palier
        rang += nb_egalites

def prefsVersBulletins(prefs, candidats, prob_blanc=0.05, prob_nul=0.05):
    """Retourne une liste de bulletins en fonction des préférences des votants 
    et des probabilités de vote blanc et nul.

    Args:
        prefs (list): Liste des préférences des votants
        candidats (list): Liste des candidats
        prob_blanc (float, optional): Probabilité de vote blanc.
        Defaults to 0.05
        prob_nul (float, optional): Probabilité de vote nul. 
        Defaults to 0.05

    Returns:
        list: Liste des bulletins
    """
    bulletins = []
    faux_bulletins = ["inconnu", "x", "vote_nul"] 
    # Liste des bulletins nuls possibles

    for ordre in prefs:
        tirage = random() #Tirage aléatoire pour déterminer le type de bulletin
        if tirage < prob_blanc: # Si le tirage est inférieur à la probabilité 
                                #de vote blanc, on ajoute un bulletin blanc
            bulletins.append("")
        elif tirage < prob_blanc + prob_nul: 
            # Si le tirage est inférieur à la somme des probabilités de vote 
            # blanc et nul, on ajoute un bulletin nul
            bulletins.append(choice(faux_bulletins))
        else: 
            #On ajoute un bulletin valide avec le candidat préféré du votant
            premier_cand = candidats[ordre[0]]
            bulletins.append(premier_cand)

    return bulletins

#=================================================================#
#                        Stats electorat
#=================================================================#

def mesElecteurs(prefs):
    """Calcule les électeurs de 1er choix pour chaque candidat.

    Args:
        prefs (list): Liste des préférences des électeurs.

    Returns:
        dict: Dictionnaire des électeurs de 1er choix pour chaque candidat.
    """
    if len(prefs) == 0: 
        #Si la liste des préférences est vide, on retourne un dictionnaire vide
        return {}

    nb_candidats = len(prefs[0])
    electeurs = {}
    for c in range(nb_candidats): 
        # Initialisation du dictionnaire des électeurs 
        # pour chaque candidat avec une liste vide
        electeurs[c] = []

    for num_votant in range(len(prefs)):
        premier_choix = prefs[num_votant][0] 
        # On récupère l'indice du candidat préféré du votant
        electeurs[premier_choix].append(num_votant) 
        # On ajoute l'indice du votant à la liste des électeurs pour le candidat préféré

    return electeurs

def genererAges(nb_votants, age_min=18, age_max=100):
    """Genere aléatoirement les âges des votants.

    Args:
        nb_votants (int): Nombre de votants
        age_min (int, optional): Age de vote minimum. Defaults to 18.
        age_max (int, optional): Age de vote maximum. Defaults to 100.

    Returns:
        list: Liste des âges des votants.
    """
    ages = []
    for _ in range(nb_votants): 
        ages.append(randint(age_min, age_max)) 
        # On génère un âge aléatoire compris entre l'âge minimum et l'âge maximum
        # pour chaque votant et on l'ajoute à la liste des âges
    return ages

def genererGenres(nb_votants):
    """Genère aléatoirement les genres des votants.

    Args:
        nb_votants (int): Nombre de votants

    Returns:
        list: Liste des genres des votants.
    """
    genres = []
    for _ in range(nb_votants):
        genres.append(choice(["homme", "femme", "autre"])) 
        # On choisit aléatoirement un genre parmi "homme", "femme" et "autre"
        # pour chaque votant et on l'ajoute à la liste des genres
    return genres

def statsElectorat(prefs, candidats, ages, genres):
    """Calcule les statistiques de l'électorat pour chaque candidat, 
    y compris la liste des électeurs, la moyenne d'âge et la 
    distribution par genre.

    Args:
        prefs (list): Liste des préférences des votants
        candidats (list): Liste des candidats
        ages (list): Liste des âges des votants
        genres (list): Liste des genres des votants

    Returns:
        dict: Dictionnaire contenant les statistiques de l'électorat
              pour chaque candidat.
    """
    electeurs_par_cand = mesElecteurs(prefs)

    modalites_genres = []
    for g in genres: 
        # On parcourt la liste des genres pour créer une liste
        #  des modalités de genre uniques
        if g not in modalites_genres:
            modalites_genres.append(g) 
            # On ajoute le genre à la liste des modalités de genre 
            # s'il n'y est pas déjà présent
    modalites_genres.sort()

    resultats = {}

    for i in range(len(candidats)):
        nom = candidats[i]
        if i in electeurs_par_cand:
            liste_el = electeurs_par_cand[i] 
            # On récupère la liste des électeurs pour le candidat actuel
        else:
            liste_el = []

        nb_el = len(liste_el)

        if nb_el > 0:
            somme_ages = 0
            for v in liste_el:
                somme_ages += ages[v] 
                # On calcule la somme des âges des électeurs
            moy_age = somme_ages / nb_el # On calcule la moyenne d'âge des électeurs

            distrib = {}
            for g in modalites_genres:
                nb_g = 0
                for v in liste_el: 
                    # On parcourt la liste des électeurs pour le candidat actuel pour 
                    # compter le nombre d'électeurs de chaque genre
                    if genres[v] == g:
                        nb_g += 1
                distrib[g] = round((nb_g / nb_el) * 100, 2) # On calcule le pourcentage 
                #d'électeurs de chaque genre pour le candidat actuel et on l'ajoute au 
                # dictionnaire de distribution par genre
        else:
            moy_age = 0.0
            distrib = {}
            for g in modalites_genres:
                distrib[g] = 0.0 # Si le candidat n'a pas d'électeurs, 
                #on initialise la moyenne d'âge à 0 et la distribution 
                # par genre à 0 pour chaque genre

        # On ajoute les statistiques calculées pour le candidat 
        # actuel au dictionnaire des résultats
        resultats[nom] = {
            "electeurs": liste_el,
            "moyenne_age": round(moy_age, 2),
            "distrib_genre": distrib,
        }

    return resultats

#=================================================================#
#                        Algos de tri
#=================================================================#

def bubble_sort(li):
    """Tri la liste en utilisant l'algoritme de trie bulle

    Args:
        li (liste): Liste à trier

    Returns:
        liste: Liste triée par ordre décroissant
    """
    for i in range(len(li) - 1):
        for j in range(len(li) - 1):
            if li[i] > li[j]:
                li[i], li[j] = li[j], li[i] 
    # On échange les éléments si l'élément à 
    # l'indice i est plus grand que l'élément à l'indice j
    return li

#=================================================================#
#                    Affichage des resultats
#=================================================================#

def afficherStatsTexte(stats):
    """Affiche les statistiques de l'électorat pour chaque candidat.

    Args:
        stats (dict): Dictionnaire contenant les statistiques de l'électorat pour chaque candidat.
    """
    for nom, data in stats.items(): # Recupère les valeurs du dictionnaire 
        #(nom:data) avec 
        # data = [electeurs: valeur, moyenne_age: valeur, distrib_genre: valeur]
        print(colored(f"Candidats: {nom}", header_col, attrs=['bold', 'underline'])) 
        # On affiche le nom du candidat avec une couleur personnalisée 
        print(colored(f"electeurs: {data['electeurs']}", info_col)) 
        # On affiche la liste des électeurs pour le candidat actuel
        print(colored(f"Moyenne d'âge: {data['moyenne_age']} ans", info_col))

        morceaux = []
        for cle, val in data["distrib_genre"].items(): 
            # On parcourt le dictionnaire de distribution par genre
            morceaux.append(f"'{cle}': {val} %") 
            # On crée une liste de chaînes de caractères représentant 
            # la distribution par genre pour le candidat actuel
        distrib_str = ", ".join(morceaux)
        print(colored(f"Distrib genree: {distrib_str}\n", info_col)) 
        # On affiche la distribution par genre pour le candidat actuel
def afficherHistogrammeVoix(prefs, candidats):
    """Affiche un histogramme du nombre de voix (1er choix) 
       pour chaque candidat.

    Args:
        prefs (list): Liste des préférences des électeurs
        candidats (list): Liste des candidats
    """
    # Compter le nombre de voix pour chaque candidat 
    # en utilisant la fonction compterVoix
    # Creer un histogramme avec matplotlib pour visualiser 
    # le nombre de voix pour chaque candidat
    voix = compterVoix(prefs)
    plt.figure(figsize=(8, 5))
    plt.bar(candidats, voix)
    plt.title("Nombre de voix (1er choix) par candidat")
    plt.xlabel("Candidats")
    plt.ylabel("Nombre de voix")
    plt.tight_layout()
    plt.show()

def afficherEvolutionSondages(candidats, nb_votants=200, nb_sondages=5, nb_modifs=25):
    """Affiche l'évolution des pourcentages de voix 
       pour chaque candidat au fil des sondages.

    Args:
        candidats (list): Liste des candidats
        nb_votants (int, optional): Nombre de votants. Defaults to 200.
        nb_sondages (int, optional): Nombre de sondages. Defaults to 5.
        nb_modifs (int, optional): Nombre de modifications. Defaults to 25.
    """
    nc = len(candidats)
    prefs_courantes = GenererListeVotant(nc, nb_votants) 
    # On génère une liste de préférences initiale pour les votants

    historique_pct = {}
    for nom in candidats:
        historique_pct[nom] = [] 
        # On initialise un dictionnaire pour stocker l'historique 
        # des pourcentages de voix pour chaque candidat

    for _ in range(nb_sondages):
        voix = compterVoix(prefs_courantes)
        for i in range(nc):
            nom = candidats[i] # On récupère le nom du candidat actuel
            if nb_votants > 0:
                pct = (voix[i] / nb_votants) * 100 
                #On calcule le pourcentage de voix pour le candidat
                #  actuel en fonction du nombre total de votants
            else:
                pct = 0.0
            historique_pct[nom].append(pct) # On ajoute le pourcentage de voix 
            #calculé à l'historique des pourcentages pour le candidat actuel

        nb_a_modifier = min(nb_modifs, nb_votants) # On détermine le nombre de 
        #votants à modifier pour le prochain sondage, en prenant le minimum 
        # entre le nombre de modifications 
        # souhaité et le nombre total de votants
        for v in sample(range(nb_votants), nb_a_modifier):
            prefs_courantes[v] = GenererUnVotant(nc) # On modifie aléatoirement
            #les préférences de certains votants pour simuler un changement
            #  d'opinion entre les sondages

    sondages_x = []
    for s in range(1, nb_sondages + 1):
        sondages_x.append(s) 
        #On crée une liste des numéros de sondage pour l'axe des x du graphique

    plt.figure(figsize=(8, 5))
    for nom in candidats:
        plt.plot(sondages_x, historique_pct[nom], marker="o", label=nom) 
        # On trace l'évolution des pourcentages de voix pour chaque candidat
        #  au fil des sondages, en utilisant des marqueurs pour chaque point
        #  de données et en ajoutant une légende pour identifier les candidats

    plt.title("Évolution des pourcentages de voix au fil des sondages")
    plt.xlabel("Numéro du sondage")
    plt.ylabel("Pourcentage de voix (%)")
    plt.xticks(sondages_x)
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.show()


def afficherRepartitionGenres(prefs, candidats, genres):
    """Affiche un graphique circulaire par candidat sur 
       la répartition par genre

    Args:
        prefs (list): Liste des préférences des électeurs
        candidats (list): Liste des candidats
        genres (list): Liste des genres des électeurs
    """
    electeurs_par_cand = mesElecteurs(prefs) 
    # On récupère un dictionnaire contenant les électeurs 
    # de 1er choix pour chaque candidat

    modalites_genres = []
    for g in genres:
        if g not in modalites_genres:
            modalites_genres.append(g) 
            # On crée une liste des modalités de genre uniques
            #  à partir de la liste des genres des électeurs
    modalites_genres.sort()

    nc = len(candidats)
    fig, axes = plt.subplots(1, nc, figsize=(4 * nc, 4)) 
    # On crée une figure avec un sous-graphique pour chaque candidat,
    #  en utilisant la fonction subplots de matplotlib 
    # pour créer une grille de graphiques
    if nc == 1:
        axes = [axes] # On s'assure que axes est toujours une liste,
        #même s'il n'y a qu'un seul candidat, pour faciliter 
        # l'itération dans la boucle suivante

    for i in range(nc):
        ax = axes[i]
        nom = candidats[i]

        if i in electeurs_par_cand:
            liste_el = electeurs_par_cand[i]
             # On récupère la liste des électeurs pour le candidat actuel
        else:
            liste_el = []

        tailles = []
        total_tailles = 0
        for g in modalites_genres:
            nb_g = 0
            for v in liste_el:
                if genres[v] == g:
                    nb_g += 1
                     # On compte le nombre d'électeurs de 
                     # chaque genre pour le candidat actuel
            tailles.append(nb_g) 
            # On ajoute le nombre d'électeurs de chaque genre à la liste 
            # des tailles pour le graphique circulaire
            total_tailles += nb_g

        if total_tailles > 0: 
            # Si le candidat a des électeurs, on crée un graphique circulaire
            #  pour représenter la répartition par genre
            ax.pie(tailles, labels=modalites_genres, autopct="%1.1f%%", startangle=90)
        else: # Si le candidat n'a pas d'électeurs, on affiche un message 
            #indiquant qu'il n'y a aucun électeur pour ce candidat
            ax.text(0.5, 0.5, "Aucun électeur", ha="center", va="center") 
            ax.set_axis_off()
        ax.set_title(nom)

    plt.suptitle("Répartition par genre de l'électorat par candidat")
    plt.tight_layout()
    plt.show()


def afficherBoxplotAges(prefs, candidats, ages):
    """Affiche un boxplot des âges des électeurs par candidat.

    Args:
        prefs (list): Liste des préférences des électeurs
        candidats (list): Liste des candidats
        ages (list): Liste des âges des électeurs
    """
    electeurs_par_cand = mesElecteurs(prefs) 
    # On récupère un dictionnaire contenant les électeurs de 1er
    #  choix pour chaque candidat
    donnees_ages = []
    labels_valides = [] # On crée une liste pour stocker les données 
    #d'âge valides pour chaque candidat et une liste pour stocker 
    # les noms des candidats ayant des électeurs

    for idx in range(len(candidats)):
        nom = candidats[idx]
        if idx in electeurs_par_cand:
            liste_el = electeurs_par_cand[idx]
             # On récupère la liste des électeurs pour le candidat actuel
        else:
            liste_el = []

        ages_cand = []
        for v in liste_el:
            ages_cand.append(ages[v]) # On crée une liste des âges des 
            #électeurs pour le candidat actuel

        if len(ages_cand) > 0: # On ne conserve que les candidats ayant 
            #au moins un électeur pour éviter d'afficher des boxplots vides
            donnees_ages.append(ages_cand)
            labels_valides.append(nom)

    plt.figure(figsize=(8, 5))
    if len(donnees_ages) > 0: # On ne crée le boxplot que s'il y
        # a des données d'âge valides à afficher
        plt.boxplot(donnees_ages)
        positions = []
        for i in range(1, len(labels_valides) + 1): 
        # On crée une liste des positions pour les 
        # étiquettes des candidats sur l'axe des x du boxplot
            positions.append(i)
        plt.xticks(positions, labels_valides)
    plt.title("Répartition des âges des électeurs par candidat")
    plt.xlabel("Candidats")
    plt.ylabel("Âge (ans)")
    plt.grid(True, axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.show()

#=================================================================#
#                        Quelques tests
#=================================================================#
def test_analyse(cands, prefs, ages, genres, nb_votants):
    """Test de l'analyse des résultats et des statistiques de l'électorat.

    Args:
        cands (list): Liste des candidats
        prefs (list): Liste des préférences des électeurs
        ages (list): Liste des âges des électeurs
        genres (list): Liste des genres des électeurs
        nb_votants (int): Nombre total d'électeurs
    """

    bulls = prefsVersBulletins(prefs, cands, 0.1, 0.1)
    sortVotesDictionnary(compterBulletins(cands, bulls))

    print()
    stats = statsElectorat(prefs, cands, ages, genres)
    afficherStatsTexte(stats)

    afficherHistogrammeVoix(prefs, cands)
    afficherEvolutionSondages(cands, nb_votants=nb_votants, nb_sondages=5, nb_modifs=10)
    afficherRepartitionGenres(prefs, cands, genres)
    afficherBoxplotAges(prefs, cands, ages)

def test_scrutins(prefs, cands):
    """Test des différents scrutins (majoritaire à 1 tour, majoritaire à 2 
       tours, vote alternatif, méthode de Borda).

    Args:
        prefs (list): Liste des préférences des électeurs
        cands (list): Liste des candidats
    """
    print()
    scrutinMaj1Tour(prefs, cands)
    print()
    scrutinMaj2Tours(prefs, cands)
    print()
    voteAlternatif(prefs, cands, False)
    print()
    voteBorda(prefs, cands)

    #automatisation du test

    prefs_auto_100 = GenererListeVotant(5, 100)
    prefs_auto_1000 = GenererListeVotant(5, 1000)
    prefs_auto_10000 = GenererListeVotant(5, 10000)

    print()
    maj1 = scrutinMaj1Tour(prefs_auto_100, cands)
    print()
    maj2 = scrutinMaj2Tours(prefs_auto_100, cands)
    print()
    alter = voteAlternatif(prefs_auto_100, cands, False)
    print()
    borda = voteBorda(prefs_auto_100, cands)

    if maj1 == maj2 == alter == borda:
        print(colored("Le gagnant est toujours le même quelque soit le vote", header_col))
    else:
        print(colored("le gagnant n'est pas le même selon tous les votes", header_col))

def main():
    """Fonction principale pour exécuter les tests de l'analyse des 
       résultats ou des scrutins."""
    print(colored(Figlet(font=font_header).renderText("Elections"), ascii_col))

    nb_cands = 5
    nb_votants = 50

    print(colored("Création de la base de données...", header_col, attrs=["italic"]))
    cands = lireListeCandidats(nb_cands)
    prefs = GenererListeVotant(nb_cands, nb_votants)
    ages = genererAges(nb_votants)
    genres = genererGenres(nb_votants)

    print()
    print(colored("Choix du test :", header_col))
    print(colored("1. Analyse des résultats", info_col))
    print(colored("2. Scrutins", info_col))
    print()
    
    choice = input(colored("Entrez votre choix : ", input_col, attrs=["bold"]))
    while choice not in ["1", "2"]:
        print(colored("(!) ERROR 01: Choix invalide.", error_col, attrs=["bold", "italic", "underline"]))
        choice = input(colored("Entrez votre choix : ", input_col, attrs=["bold"]))
        print()

    if choice == "1":
        print(colored(Figlet(font=font_infos).renderText("Analyse"), ascii_col))
        test_analyse(cands, prefs, ages, genres, nb_votants)
    elif choice == "2":
        print(colored(Figlet(font=font_infos).renderText("Scrutins"), ascii_col))
        test_scrutins(prefs, cands)
    
    replay = input(colored("Voulez-vous refaire un test ? [O]/[N] : ", input_col, attrs=["bold"])).upper()
    while replay not in ["O", "N"]:
        print(colored("(!) ERROR 01: Choix invalide.", error_col, attrs=["bold", "italic", "underline"]))
        replay = input(colored("Voulez-vous refaire un test ? [O]/[N] : ", input_col, attrs=["bold"])).upper()
    
    if replay == "O":
        print()
        main()

main()

#============= Error sheet =============#
#
# Error 01: Choix invalide.
#   Le programme attend un choix valide de l'utilisateur.
#  Si un autre caractère est entré, le programme affiche
#  ce message d'erreur et redemande le choix.
#
# Error 02: Candidat déjà existant ou nom vide.
#   Le programme attend un nom de candidat unique et non vide. 
# Si l'utilisateur entre un nom déjà existant ou laisse le champ vide, 
# le programme affiche ce message d'erreur et redemande le nom du candidat.