from random import choice, randint, random
from random import sample
import matplotlib.pyplot as plt
from termcolor import colored
from pyfiglet import Figlet

#================ Fonts =============#

font_1 = "big"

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
    c = input(colored("Entrez un candidat: ", "blue"))

    while c in cands or c == "":
        print(colored("(!) ERROR 02: Candidat déjà existant ou nom vide.", "red"))
        c = input(colored("Entrez un candidat: ", "red"))

    return c

def lireListeCandidats(n):
    """Creer une liste de candidats en demandant les noms a l'utlisateur
    Args:
        n (int) : nombre de candidats 

    Returns:
        list : liste des noms des candidats
    """
    cands = []

    for _ in range(n):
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
        ind = randint(0, len(liste) - 1)
        liste[i], liste[ind] = liste[ind], liste[i]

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
        vote.append(i)

    melanger(vote)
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
        vote = GenererUnVotant(nc)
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
            candidats += " ; " + cands[prefs[i]]
        else:
            candidats += cands[prefs[i]]

    print(f"Prefs du votant {v} : {candidats}")


def main1_3():
    """Genere la liste de votant et les votes de chaque votant, affiche l'ordre de preference des candidats pour chaque votant entre par l'utilisateur
    Args:
        None
    
    Returns:
        None
    """
    nv = int(input("Entrez le nombre de votants: "))
    nc = int(input("Entrez le nombre de candidats: "))

    cands = lireListeCandidats(nc)
    prefs = GenererListeVotant(nc, nv)
    v = int(input("Entrez un numero de votant: "))

    while 0 <= v < nv:
        affichePrefs(prefs[v], cands, v)
        v = int(input("Entrez un numero de votant: "))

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
        voix[prefs[i][0]] += 1 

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
            max_voix = voix[i]
            id_gagnants = [i]
        elif voix[i] == max_voix:
            id_gagnants.append(i)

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
    
    if len(id_gagnants) == 1:
        print(f"Gagnant : {candidats[id_gagnants[0]]} avec {voix[id_gagnants[0]]} voix.")
    else:
        name_gagnants = ""
        for i in id_gagnants:
            name_gagnants += candidats[i] + ", "
            
        print(f"Les candidats suivants sont à égalité : {name_gagnants[:-2]} avec {voix[id_gagnants[0]]} voix chacun.")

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
            if candidats[i] == e:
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

    for i in range(len(prefs)):
        j = 0
        while prefs[i][j] not in qualifs_ind:
            j += 1
        voix[prefs[i][j]] += 1


    voix_ter = []
    for i in range(len(voix)):
        if i in qualifs_ind:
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
        premier = 1
        second = 0
        
    for i in range(2, len(voix)):
        if voix[i] >= voix[premier]:
            second = premier
            premier = i
        elif voix[i] >= voix[second]:
            second = i
            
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
    
    print(f"1er tour : Qualifiés -> {candidats[c1]} ({voix_t1[c1]} voix) et {candidats[c2]} ({voix_t1[c2]} voix)")
    
    qualif = [candidats[c1], candidats[c2]]

    voix_t2 = compterVoixSel(prefs, qualif, candidats)
    if voix_t2[0] >= voix_t2[1]:
        gagnant_final = 0
    else:
        gagnant_final = 1
        
    print(f"Gagnant du 2nd tour: {candidats[gagnant_final]} avec {voix_t2[gagnant_final]} voix")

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
        int : indice du candidat qui est classé le moins de fois premier par les votants
    """
    min_i = minimum(voix)
    minis = []

    for i in range(len(voix)):
        if voix[i] == voix[min_i]:
            minis.append(i)

    return minis[0]

#rajouter le nombre de voix pour le gagnant

def voteAlternatif(prefs, candidats, disp):
    """Oragnise un vote selon la methode de vote alternatif
    Args:
        prefs (list): Liste des préférences des électeurs.
        candidats (list): Liste des candidats
        disp (bool): Booleen indiquant si le programme affiche les etapes du vote

    Returns:
        str : Nom du candidat gagnant.
    """
    qualifs = []
    for e in candidats:
        qualifs.append(e)

    while len(qualifs) > 1:
        voix = compterVoixSel(prefs, qualifs, candidats)
        i_per = perdant(voix)
        if disp:
            print(f"{qualifs[i_per]} est éliminé avec {voix[i_per]} voix")
        qualifs.pop(i_per)

    print(f"le gagnant est {qualifs[0]}")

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
    gagnant = 0

    for i in range(len(voix)):
        if voix[i] > voix[gagnant]:
            gagnant = i
    print(f"le gagnant est {candidats[gagnant]} avec {voix[gagnant]} voix")

    for i in range(len(voix)):
        if i != gagnant:
            print(f"le candidat {candidats[i]} a recu {voix[i]} votes")

    return candidats[gagnant]

#=================================================================#
#                       Analyse des Resultats
#=================================================================#

def compterBulletins(cands, bulls):
    """Compte les voix et les assignent à la bonne clé

    Args:
        cands (list): Liste des candidats officiels
        bulls (list): Liste des bulletins

    Returns:
        dict: Dictionnaire des résultats (nom:voix)
    """
    votes = candidatsDictionnaryMaker(cands, bulls)
    for i in bulls:
        if i in cands:
            votes[i] += 1
        elif i == "":
            votes["blanc"] += 1
        else:
            votes["nul"] += 1
    return votes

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
    print(votes)
    return votes

def cleanedDictionnary(votes):
    """Enleve les les élements {blanc} et {nul}

    Args:
        votes (dictionnary): Dictionnaire des résultats (nom:voix)

    Returns:
        liste: Nombres de voix sans répétitions
    """
    liste_voix = []
    liste_voix_count = []
    for i in votes:
            if i != "blanc" and i != "nul":
                liste_voix_count.append(votes[i])
                if votes[i] not in liste_voix:
                    liste_voix.append(votes[i])
    return liste_voix, liste_voix_count

def sortVotesDictionnary(votes):
    """Affiche les résultats du vote en triant les candidats par nombre de voix décroissant.

    Args:
        votes (dictionnary): Dictionnaire des résultats (nom:voix)
    """
    liste_voix, liste_voix_count = cleanedDictionnary(votes)
    liste_voix = bubble_sort(liste_voix)

    rang = 1
    for i in range(len(liste_voix)):
        score = liste_voix[i]
        count = 0  
        nb_egalites = 0

        for candidat in votes:
            if votes[candidat] == score and candidat != "blanc" and candidat != "nul":
                nb_egalites += 1
                if count > 0:
                    print(f"- {candidat} {score} ({score/sum(liste_voix_count)*100:.1f} %)\n")
                else:
                    count += 1
                    print(f"{rang} {candidat} {score} ({score/sum(liste_voix_count)*100:.1f} %)\n")

        # Avance le rang du nombre de candidats affichés à ce palier
        rang += nb_egalites

def prefsVersBulletins(prefs, candidats, prob_blanc=0.05, prob_nul=0.05):
    """Retourne une liste de bulletins en fonction des préférences des votants et des probabilités de vote blanc et nul.

    Args:
        prefs (list): Liste des préférences des votants
        candidats (list): Liste des candidats
        prob_blanc (float, optional): Probabilité de vote blanc. Defaults to 0.05.
        prob_nul (float, optional): Probabilité de vote nul. Defaults to 0.05.

    Returns:
        list: Liste des bulletins
    """
    bulletins = []
    faux_bulletins = ["inconnu", "x", "vote_nul"]

    for ordre in prefs:
        tirage = random()
        if tirage < prob_blanc:
            bulletins.append("")
        elif tirage < prob_blanc + prob_nul:
            bulletins.append(choice(faux_bulletins))
        else:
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
        return {}

    nb_candidats = len(prefs[0])
    electeurs = {}
    for c in range(nb_candidats):
        electeurs[c] = []

    for num_votant in range(len(prefs)):
        premier_choix = prefs[num_votant][0]
        electeurs[premier_choix].append(num_votant)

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
    return genres

def statsElectorat(prefs, candidats, ages, genres):
    """Calcule les statistiques de l'électorat pour chaque candidat, y compris la liste des électeurs, la moyenne d'âge et la distribution par genre.

    Args:
        prefs (list): Liste des préférences des votants
        candidats (list): Liste des candidats
        ages (list): Liste des âges des votants
        genres (list): Liste des genres des votants

    Returns:
        dict: Dictionnaire contenant les statistiques de l'électorat pour chaque candidat.
    """
    electeurs_par_cand = mesElecteurs(prefs)

    modalites_genres = []
    for g in genres:
        if g not in modalites_genres:
            modalites_genres.append(g)
    modalites_genres.sort()

    resultats = {}

    for i in range(len(candidats)):
        nom = candidats[i]
        if i in electeurs_par_cand:
            liste_el = electeurs_par_cand[i]
        else:
            liste_el = []

        nb_el = len(liste_el)

        if nb_el > 0:
            somme_ages = 0
            for v in liste_el:
                somme_ages += ages[v]
            moy_age = somme_ages / nb_el

            distrib = {}
            for g in modalites_genres:
                nb_g = 0
                for v in liste_el:
                    if genres[v] == g:
                        nb_g += 1
                distrib[g] = round((nb_g / nb_el) * 100, 2)
        else:
            moy_age = 0.0
            distrib = {}
            for g in modalites_genres:
                distrib[g] = 0.0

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
    return li

#=================================================================#
#                    Affichage des resultats
#=================================================================#

def afficherStatsTexte(stats):
    """Affiche les statistiques de l'électorat pour chaque candidat.

    Args:
        stats (dict): Dictionnaire contenant les statistiques de l'électorat pour chaque candidat.
    """
    for nom, data in stats.items(): # Recupère les valeurs du dictionnaire (nom:data) avec data = [electeurs: valeur, moyenne_age: valeur, distrib_genre: valeur]
        print(nom)
        print(f"electeurs: {data['electeurs']}")
        print(f"Moyenne d'âge: {data['moyenne_age']} ans")

        morceaux = []
        for cle, val in data["distrib_genre"].items():
            morceaux.append(f"'{cle}': {val} %")
        distrib_str = ", ".join(morceaux)
        print(f"Distrib genree: {distrib_str}\n")

def afficherHistogrammeVoix(prefs, candidats):
    """Affiche un histogramme du nombre de voix (1er choix) pour chaque candidat.

    Args:
        prefs (list): Liste des préférences des électeurs
        candidats (list): Liste des candidats
    """
    voix = compterVoix(prefs)
    plt.figure(figsize=(8, 5))
    plt.bar(candidats, voix)
    plt.title("Nombre de voix (1er choix) par candidat")
    plt.xlabel("Candidats")
    plt.ylabel("Nombre de voix")
    plt.tight_layout()
    plt.show()


def afficherEvolutionSondages(candidats, nb_votants=200, nb_sondages=5, nb_modifs=25):
    """Affiche l'évolution des pourcentages de voix pour chaque candidat au fil des sondages.

    Args:
        candidats (list): Liste des candidats
        nb_votants (int, optional): Nombre de votants. Defaults to 200.
        nb_sondages (int, optional): Nombre de sondages. Defaults to 5.
        nb_modifs (int, optional): Nombre de modifications. Defaults to 25.
    """
    nc = len(candidats)
    prefs_courantes = GenererListeVotant(nc, nb_votants)

    historique_pct = {}
    for nom in candidats:
        historique_pct[nom] = []

    for _ in range(nb_sondages):
        voix = compterVoix(prefs_courantes)
        for i in range(nc):
            nom = candidats[i]
            if nb_votants > 0:
                pct = (voix[i] / nb_votants) * 100
            else:
                pct = 0.0
            historique_pct[nom].append(pct)

        nb_a_modifier = min(nb_modifs, nb_votants)
        for v in sample(range(nb_votants), nb_a_modifier):
            prefs_courantes[v] = GenererUnVotant(nc)

    sondages_x = []
    for s in range(1, nb_sondages + 1):
        sondages_x.append(s)

    plt.figure(figsize=(8, 5))
    for nom in candidats:
        plt.plot(sondages_x, historique_pct[nom], marker="o", label=nom)

    plt.title("Évolution des pourcentages de voix au fil des sondages")
    plt.xlabel("Numéro du sondage")
    plt.ylabel("Pourcentage de voix (%)")
    plt.xticks(sondages_x)
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.show()


def afficherRepartitionGenres(prefs, candidats, genres):
    """Affiche un graphique circulaire par candidat sur la répartition par genre.

    Args:
        prefs (list): Liste des préférences des électeurs
        candidats (list): Liste des candidats
        genres (list): Liste des genres des électeurs
    """
    electeurs_par_cand = mesElecteurs(prefs)

    modalites_genres = []
    for g in genres:
        if g not in modalites_genres:
            modalites_genres.append(g)
    modalites_genres.sort()

    nc = len(candidats)
    fig, axes = plt.subplots(1, nc, figsize=(4 * nc, 4))
    if nc == 1:
        axes = [axes]

    for i in range(nc):
        ax = axes[i]
        nom = candidats[i]

        if i in electeurs_par_cand:
            liste_el = electeurs_par_cand[i]
        else:
            liste_el = []

        tailles = []
        total_tailles = 0
        for g in modalites_genres:
            nb_g = 0
            for v in liste_el:
                if genres[v] == g:
                    nb_g += 1
            tailles.append(nb_g)
            total_tailles += nb_g

        if total_tailles > 0:
            ax.pie(tailles, labels=modalites_genres, autopct="%1.1f%%", startangle=90)
        else:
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
    donnees_ages = []
    labels_valides = []

    for idx in range(len(candidats)):
        nom = candidats[idx]
        if idx in electeurs_par_cand:
            liste_el = electeurs_par_cand[idx]
        else:
            liste_el = []

        ages_cand = []
        for v in liste_el:
            ages_cand.append(ages[v])

        if len(ages_cand) > 0:
            donnees_ages.append(ages_cand)
            labels_valides.append(nom)

    plt.figure(figsize=(8, 5))
    if len(donnees_ages) > 0:
        plt.boxplot(donnees_ages)
        positions = []
        for i in range(1, len(labels_valides) + 1):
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
    """Test des différents scrutins (majoritaire à 1 tour, majoritaire à 2 tours, vote alternatif, méthode de Borda).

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
        print(colored("Le gagnant est toujours le même quelque soit le vote", "green"))
    else:
        print(colored("le gagnant n'est pas le même selon tous les votes", "magenta"))

def main():
    """Fonction principale pour exécuter les tests de l'analyse des résultats ou des scrutins."""
    print(colored(Figlet(font=font_1).renderText("Elections"), "magenta"))

    nb_cands = 5
    nb_votants = 50

    print(colored("Création de la base de données...", "white", "on_yellow"))
    cands = lireListeCandidats(nb_cands)
    prefs = GenererListeVotant(nb_cands, nb_votants)
    ages = genererAges(nb_votants)
    genres = genererGenres(nb_votants)

    print()
    print(colored("Choix du test :", "white", "on_magenta"))
    print(colored("1. Analyse des résultats", "cyan"))
    print(colored("2. Scrutins", "cyan"))
    print()
    choice = input(colored("Entrez votre choix : ", "green"))

    if choice == "1":
        test_analyse(cands, prefs, ages, genres, nb_votants)
    elif choice == "2":
        test_scrutins(prefs, cands)
    else:
        print(colored("(!) ERROR 01: Choix invalide.", "red"))
        main() 

main()


#============= Error sheet =============#
#
# Error 01: Choix invalide.
#   Le programme attend un choix valide de l'utilisateur. Si un autre caractère est entré, le programme affiche ce message d'erreur et redemande le choix.
#
# Error 02: Candidat déjà existant ou nom vide.
#   Le programme attend un nom de candidat unique et non vide. Si l'utilisateur entre un nom déjà existant ou laisse le champ vide, le programme affiche ce message d'erreur et redemande le nom du candidat.