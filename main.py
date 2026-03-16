
import util
import numpy as np
import random as rd
import time
import matplotlib.pyplot as plt

#%%
"""
Fonction pour généré des coordonées aléatoire 
"""


def cree_test(nb_point):
    coords=[]
    while len(coords)!=nb_point:
        point=np.random.uniform(-50,50,size=(2))
        point=np.round(point,2)
        if not any(np.array_equal(point, p) for p in coords):
            coords.append(list(point))
    return np.array(coords)

#%%
"""
Algorithme exhaustif 
"""
#%%
def determine_tournee(coords,curr=[]):
    """
    Fonction récursive avec back-tracking pour explorer toutes les permutations
    """
    global res
    
    #quand la tournée contient tout les point on calcul sa distance totale
    if len(curr)==len(coords):
        #mise à jour de la meilleure tournée
        if util.distance_totale(curr)<res["distance_opti"]:
            res["tournee_opti"]= curr.copy()
            res["distance_opti"] = util.distance_totale(curr)
        return
            
    #back-tracking on arrête l'exploration dès que la branche ne peut plus êtres optimal 
    if util.distance_totale(curr)>=res["distance_opti"]:
        return
    #on ajoute un point à la branche 
    for point in coords:
        if not any(np.array_equal(point, p) for p in curr):
            curr.append(point)
            determine_tournee(coords,curr)
            curr.pop()
            
    
def calcule_tournee_exhaustif(coords):
    """
    Fonction qui calcul la tournee optimal de facons exhaustive
    """
    global res
    #on initialise la tournée optimal à une distance infinie
    res={"distance_opti": float("inf"),
         "tournee_opti": [] }
    
    determine_tournee(coords)
    
    return res["tournee_opti"]

#%%
"""
Test de la méthode exhaustive sur le problème 1
"""
coords = util.lire_fichier_coords('exemple1.txt')
tournee = calcule_tournee_exhaustif(coords)
util.affiche_tournee(tournee)

#%%
"""
Heuristique globale 
"""
#%%
"""
1er Heuristique global : algorithme glouton
"""

def min_distance(p1, coords_non_visité):
    """
    Fonction qui prend en argument un point p1 de coordonnées (x,y)
    et une liste de coordonées. Et qui renvoit le point le plus 
    proche de p1.
    """
    #On initialise la distance minimale à l'infini
    distance_min = float("inf")
    ind=0
    
    #Pour chaque point non visité
    for i in range(len(coords_non_visité)):
        #On calcul la distance
        distance_temp = util.distance(p1, coords_non_visité[i])
        
        #Si la distance est inférieure à la distance minimale
        if distance_temp < distance_min: 
            #On change notre distance minimale et on change l'indice du minimum
            distance_min = distance_temp   
            ind=i
        
    #On renvoit le point le plus proche
    return coords_non_visité[ind]
    

def calcule_tournee_glouton(coords):
    """
    Algorithme glouton pour calculer la tournée
    prend en argument le tableau des coordonnés
    """
    #On convertit le tableau en liste
    coords_non_visité = coords.tolist()
    
    #On initialise notre trajet
    trajet=[]
    
    for i in range(len(coords)):
        #Si le jardinier n'a pas encore commencé sa tournée
        if trajet==[]:
            #On cherche l'arbre le plus proche de (0,0)
            pi = min_distance((0,0), coords_non_visité)
        
        else :
            #On cherche l'arbre le plus proche du dernier arbre visité
            pi = min_distance(trajet[-1], coords_non_visité)
        
        trajet.append(pi)
        #On retire l'arbre le plus proche de la liste 
        coords_non_visité.remove(trajet[-1])
        
    return trajet

#%%
"""
Test de la méthode gloutone sur les deux problèmes
"""

#test exemple 1
coords = util.lire_fichier_coords('exemple1.txt')
tournee = calcule_tournee_glouton(coords)
util.affiche_tournee(tournee)

#test exemple 2
coords = util.lire_fichier_coords('exemple2.txt')
tournee = calcule_tournee_glouton(coords)
util.affiche_tournee(tournee)

#%%
""" 
2eme Heuristique global : on prend des tournées aléatoires et on garde la plus optimisée
"""

def calcule_tournee_aleatoire(coords,nb_iter): 
    """ 
    Fonction qui crée des tournées aléatoires et garde la plus optimisée
    """
    
    meilleures_coords = np.zeros(np.shape(coords))
    meilleure_l = util.distance_totale(coords) 
    
    print("Nombre de possibilités :", np.shape(coords)[0])
    for i in range(nb_iter): # On crée nb_iter tournées aléatoires
        np.random.shuffle(coords) # Tournée aléatoire
        distance = util.distance_totale(coords)
        if distance < meilleure_l : # Si la tournée est meilleure, on la garde
            meilleure_l = distance
            meilleures_coords = coords.copy()
            util.affiche_tournee(meilleures_coords)
        if i%100 == 0 : # Affichage du nombre d'étapes, toute les 100 étapes
            print("Etape :", i+1)
    
    return meilleures_coords

#%%
"""
Test de la méthode heuristique aléatoire sur les deux problèmes
"""

#problème 1
coords = util.lire_fichier_coords('exemple1.txt')
tournee = calcule_tournee_aleatoire(coords,400)
util.affiche_tournee(tournee)

#problème 2
coords = util.lire_fichier_coords('exemple2.txt')
tournee = calcule_tournee_aleatoire(coords,10000)
util.affiche_tournee(tournee)



#%%

"""
Stratégie d'amélioration locale 
"""

#%%


"""
1er strategie : A partir d'une tournée on determine la position optimal d'un point 
c'est a dire celle qui minimise la distance puis on lui affecte cette position
"""

def position_optimal(tournee, p):
    """ 
    Fonction qui determine la postion optimal d'un point dans une tournee
    """
    tournee = list(tournee)
    n = len(tournee)
    distance_opti = float("inf")
    tournee_opti = None
    #on supprime le point que l'on veut replacer dans le chemin
    for k in range(n):
        if np.array_equal(tournee[k], p):
            del tournee[k]
            break
        
    #on determine la position optimal de ce point
    for k in range(n):
        tournee.insert(k, p)
        if util.distance_totale(tournee) < distance_opti:
            tournee_opti = tournee.copy()
            distance_opti=util.distance_totale(tournee)
        tournee.pop(k)

    return np.array(tournee_opti)



def optim1(coords,nb_ite,nb_init,random_order=True,quiet=True):
    """ 
    Fonction qui applique la stratégie d'amélioration local sur tout les point de la tournée
    -un nombre nb_ite de fois
    -dans un ordre aléatoire si random_order=True
    -refait l'expérience un nombre nb_init de fois (peut etre intéressant si random_order=True)
    -affiche la progression de l'algorithme si quiet=False
    """
    #on initialise la meilleure tournée sur les nb_init experiences
    tournee_opti=None
    distance_opti=float("inf")
    n=len(coords)
    
    for e in range(nb_init):
        if not quiet:
            print("Expérience n° : "+str(e+1))
        
        tournee=coords.copy()
            

        for k in range(nb_ite):
            
            if not quiet:
                if k % (nb_ite // 10) == 0:
                    print(f"{(k / nb_ite) * 100:.0f} % effectué")
                
            if random_order:
                #on crée une liste d'indice que l'on mélange
                order=[i for i in range(n)]
                np.random.shuffle(order)
                for i in order:
                    tournee=position_optimal(tournee,coords[i])
                
            else:    
                #on prend les point dans l'ordre de la tournée
                for i in range(n):
                    tournee=position_optimal(tournee,coords[i])
        
            #mise à jour de la solution optimale 
            if util.distance_totale(tournee)<distance_opti:
                tournee_opti=tournee.copy()
                distance_opti=util.distance_totale(tournee)
                if not quiet:
                    util.affiche_tournee(tournee_opti)
                
        
    return tournee_opti

#%%
"""
Test de optim1 sur les deux problèmes
"""
#%%

"""
Sur le problème1
"""

#dans l'ordre croissant de la tournée
coords = util.lire_fichier_coords('exemple1.txt')
tournee = optim1(coords,10,1,quiet=False)
util.affiche_tournee(tournee)

#dans un ordre aléatoire
coords = util.lire_fichier_coords('exemple1.txt')
tournee = optim1(coords,10,1,random_order=True,quiet=False)
util.affiche_tournee(tournee)
#%%
"""
Sur le problème2
"""

#en partant des coordonees de base (sans heuristique global)

#dans l'ordre croissant de la tournée
coords = util.lire_fichier_coords('exemple2.txt')
tournee = optim1(coords,15,1,quiet=False)
util.affiche_tournee(tournee)

#dans un ordre aléatoire
coords = util.lire_fichier_coords('exemple2.txt')
tournee = optim1(coords,15,1,random_order=True,quiet=False)
util.affiche_tournee(tournee)

#%%
#en partant de la solution gloutonne

#dans l'ordre croissant de la tournée
coords = util.lire_fichier_coords('exemple2.txt')
tournee = calcule_tournee_glouton(coords)
tournee = optim1(tournee,15,1,quiet=False)
util.affiche_tournee(tournee)

#dans un ordre aléatoire
coords = util.lire_fichier_coords('exemple2.txt')
tournee = calcule_tournee_glouton(coords)
tournee = optim1(tournee,15,1,random_order=True,quiet=False)
util.affiche_tournee(tournee)


#%%
"""
2eme strategie : A partir d'une tournée on prend une fenêtre de point sucessif a laquelle on aplique 
l'algortihme exhausitf pour determiner l'ordre optimal sur cette fenetre 
"""

def distance_fenetre(pi, pf, fenetre):
    """ 
    Fonction qui calcule la distance totale d'une fenetre en partant 
    du point pi et en arrivant au point pf
    """
    if len(fenetre) == 0:
        return util.distance(pi, pf)
    
    dist = util.distance(pi, fenetre[0]) + util.distance(fenetre[-1], pf)
    for i in range(1, len(fenetre)):
        dist += util.distance(fenetre[i], fenetre[i - 1])
    return dist


def determine_fenetre(fenetre, pi, pf, curr=None):
    """
    Fonction qu'il calcule la tournée optimale d'une fenetre entourée par les points pi (départ) et pf (arrivé)
    """
    
    global res_fenetre
    
    if curr is None:
        curr = []
    
    #quand on a ajouté tous les points de la tournée on calcul sa distance 
    if len(curr) == len(fenetre):
        d = distance_fenetre(pi, pf, curr)
        #mise à jour de la solution optimale
        if d < res_fenetre["distance_opti"]:
            res_fenetre["fenetre_opti"] = curr.copy()
            res_fenetre["distance_opti"] = d
        return

    if distance_fenetre(pi, pf, curr) >= res_fenetre["distance_opti"]:
        return

    for point in fenetre:
        if not any(np.array_equal(point, p) for p in curr):
            curr.append(point)
            determine_fenetre(fenetre, pi, pf, curr)
            curr.pop()


def optim_fenetre(tournee, ind, taille_f):
    """
    Fonction qui calcule la fenetre optimale et l'applique a la tournée
    """
    global res_fenetre
    
    #initialisation des paramètres 
    res_fenetre = {
        "fenetre_opti": [],
        "distance_opti": float("inf")
    }

    pi = tournee[ind]
    pf = tournee[ind + taille_f + 1]
    fenetre = tournee[ind + 1:ind + 1 + taille_f].copy()
    

    determine_fenetre(fenetre, pi, pf)
    
    # Remplacement seulement si résultat valide (on a eu parfois des bug)
    if len(res_fenetre["fenetre_opti"]) == taille_f:
        tournee[ind + 1:ind + 1 + taille_f] = res_fenetre["fenetre_opti"]



            
            
def optim2(tournee, nb_ite, taille_f, random=True, glissant=False,quiet=True):
    """
    Applique la stratégie d'amélioration locale
    -sur une fenêtre de taille taille_f
    -un nombre nb_ite fois
    -à un endroit aléatoire si random=True
    -balaie toute la tournée si random=False
          -si glissant=True l'algorithme decale la fenetre d'un indice jusqu'à avoir balayé toute la tournée 
          -si glissant=False l'algorithme balaie toute la tournée par fenetre disjointe 
    """
    n = len(tournee)
    
    if random:
        for k in range(nb_ite):
            #on chosit un indice aléatoire ou appliquer la fenetre
            ind = np.random.randint(0, n - taille_f - 2)
            optim_fenetre(tournee, ind, taille_f)
            if not quiet:
                util.affiche_tournee(tournee)

    else:
        if glissant:
            max_ind = n - taille_f - 2
            for ind in range(max_ind + 1):  # glissement avec pas de 1
                optim_fenetre(tournee, ind, taille_f)
                if not quiet:
                    util.affiche_tournee(tournee)
        else:
            nb_fenetre = (n - 3) // taille_f  # -3 pour tenir compte de pi et pf
            for k in range(nb_fenetre):
                ind = k * taille_f
                if ind + taille_f + 2 < n:
                    optim_fenetre(tournee, ind, taille_f)
                    if not quiet:
                        util.affiche_tournee(tournee)

            # Reste de la tournée à la fin
            reste = (n - 3) % taille_f
            if reste != 0 and n - taille_f - 2 > (nb_fenetre - 1) * taille_f:
                ind = n - taille_f - 2
                optim_fenetre(tournee, ind, taille_f)
                if not quiet:
                    util.affiche_tournee(tournee)

    return tournee

#%%

"""
Test de optim2 
"""

#%%
"""
Sur le problème 2
"""
#en partant des coordonées de base

#avec des fenêtres aléatoires
coords = util.lire_fichier_coords('exemple2.txt')
tournee=optim2(coords,100,7,quiet=False)
util.affiche_tournee(tournee)

#en balayant toute la tournée par des fenetres disjointes
coords = util.lire_fichier_coords('exemple2.txt')
tournee=optim2(coords,100,7,random=False,quiet=False)
util.affiche_tournee(tournee)

#en balyant toute la tournée par des fenêtres glissantes
coords = util.lire_fichier_coords('exemple2.txt')
tournee=optim2(coords,100,7,random=False,glissant=True,quiet=False)
util.affiche_tournee(tournee)

#en partant de la solution gloutone
coords = util.lire_fichier_coords('exemple2.txt')
tournee_gloutone=calcule_tournee_glouton(coords)

#avec des fenêtres aléatoires
tournee=optim2(tournee_gloutone,100,7,quiet=False)
util.affiche_tournee(tournee)

#en balayant toute la tournée par des fenetres disjointes
tournee=optim2(tournee_gloutone,100,7,random=False,quiet=False)
util.affiche_tournee(tournee)

#en balyant toute la tournée par des fenêtres glissantes
tournee=optim2(tournee_gloutone,100,7,random=False,glissant=True,quiet=False)
util.affiche_tournee(tournee)

    
#%%
"""
Fonction pour mesurer le temps d'execution d'une fonction f
"""

def mesure_temps_exec(f,nb_point_max,nb_exp,nb_point_min=0,quiet=True):
     
    temps=[]
    
    for k in range(nb_point_min,nb_point_max+1):
        temps_tot=0
        if not quiet:
            print("nb_point : "+str(k))
        
        for i in range(nb_exp):
            coords=cree_test(k)
            #mesure du temps d'execution
            t0=time.time()
            tournee=f(coords)
            t1=time.time()
            temps_tot+=(t1-t0)
            
        
        temps.append(temps_tot/nb_exp)
    
    nb_point=[k for k in range(nb_point_min,nb_point_max+1)]
    plt.plot(nb_point,temps)
    plt.xlabel("Nombre de points ")
    plt.ylabel("Temps d'exécution (s)")
    plt.title("Temps d'execution en fonction du nombre de points")
    plt.show()
    return
            
#%%

mesure_temps_exec(calcule_tournee_exhaustif,5,5)

#%%
"""
Méthode du recuit simulé
"""
#%%
"""
Fonction de probabilité
"""
def proba(delta_E,T):
    if delta_E<0:
        return 1
    else:
        return np.exp(-delta_E/T)
    
#%%

"""
Différententes fonctions de température pour la méthode recuit simulé 
"""

def temperature1(T0,k):
    """ 
    Fonction de température qui décroit rapidement pour les petites températures
    """
    return T0*(0.999)**(k+1)

def temperature2(T0, k, beta=0.001):
    """ 
    Fonction de température qui décroit plus lentement
    """
    return T0 / (1 + beta * k)

#%%
"""
Différentes fonctions de voisinage pour la méthode recuit simulé 
"""

def voisin1(tournee):
    """
    Prend deux points au hasard puis les echanges
    """
    n=len(tournee)
    ind1,ind2=np.random.choice(n, 2, replace=False)
    
    new_ind1=tournee[ind2]
    new_ind2=tournee[ind1]
    tournee_vois=tournee.copy()
    tournee_vois[ind1]=new_ind1
    tournee_vois[ind2]=new_ind2
    return tournee_vois



def voisin2(tournee):
    """
    Prend un point au hasard puis l'échange avec son voisin
    """
    n=len(tournee)-1
    ind1=rd.randint(0,n-1)
    ind2=ind1+1
    
    new_ind1=tournee[ind2]
    new_ind2=tournee[ind1]
    tournee_vois=tournee.copy()
    tournee_vois[ind1]=new_ind1
    tournee_vois[ind2]=new_ind2
    return tournee_vois



def voisin3(tournee):
    """
    Prend deux indices au hasard puis inverse le sens de parcours entre ces deux indices
    """
    n = len(tournee)
    i, j = sorted(np.random.choice(n, 2, replace=False))
    new_tour = tournee.copy()
    new_tour[i:j+1] = new_tour[i:j+1][::-1]
    return new_tour


def voisin4(tournee):
    """
    Prend une fenetre de trois points située au hasard dans la tournée et la mélange de façon aléatoire
    """
    n = len(tournee)
    i = np.random.choice(n - 3)
    new_tour = tournee.copy()
    segment = new_tour[i:i+3].copy()  
    np.random.shuffle(segment)        
    new_tour[i:i+3] = segment         
    return new_tour    

        
#%%       

def tournee_recuit_sim(coords, nb_ite, T0, voisin, proba,temp,init=None,quiet=True):
    """
    Fonction de recuit simulé
    """
    
    
    T=T0
    
    tournee=init(coords) if init else coords.copy()
    
    if not init:
        np.random.shuffle(tournee)

    tournee_opt=tournee.copy()
    distance_opt=util.distance_totale(tournee)

    for k in range(nb_ite):
        if not quiet:
            if k % (nb_ite // 10) == 0:
                print(f"{(k / nb_ite) * 100:.0f} % effectué")
            
            
        tournee_vois=voisin(tournee)
        dist_vois=util.distance_totale(tournee_vois)
        dist_courante=util.distance_totale(tournee)
        delta_E=dist_vois - dist_courante
        p=proba(delta_E, T)
        n=rd.uniform(0, 1)
        
        if n<=p:
            tournee=tournee_vois.copy()
            if not quiet:
                util.affiche_tournee(tournee)
    
        T=temp(T0,k)
        if not quiet:
            if k % (nb_ite // 100) == 0:
                print(f"Température actuelle : {T}")
        
        if dist_vois < distance_opt:
            tournee_opt=tournee_vois.copy()
            distance_opt=dist_vois

    return tournee_opt, tournee


#%%
coords = util.lire_fichier_coords('exemple2.txt')
tournee_opt,tournee = tournee_recuit_sim(coords,50000,5, voisin1, proba,temperature2,calcule_tournee_glouton)
tournee_opt=optim1(tournee_opt,15,1)
util.affiche_tournee(tournee_opt)
#%%
coords = util.lire_fichier_coords('exemple2.txt')
tournee_opt,tournee = tournee_recuit_sim(coords,50000,5, voisin2, proba,temperature2,calcule_tournee_glouton)
tournee_opt=optim1(tournee_opt,15,1)
util.affiche_tournee(tournee_opt)
#%%
for k in range(1):
    coords = util.lire_fichier_coords('exemple2.txt')
    tournee_opt,tournee = tournee_recuit_sim(coords,500000,500,voisin3, proba,temperature2,calcule_tournee_glouton,quiet=False)
    tournee_opt = optim2(tournee_opt, 100, 7,random=True)

#%%
coords = util.lire_fichier_coords('exemple2.txt')
tournee_opt,tournee = tournee_recuit_sim(coords,60000,7, voisin4, proba,temperature2,calcule_tournee_glouton)
tournee_opt=optim2(tournee,100,7)
util.affiche_tournee(tournee_opt)

#%%
"""
Test du recuit simulé sur le problème2 en partant de la solution gloutonne 
"""
coords = util.lire_fichier_coords('exemple2.txt')
#%%
"""
Avec différentes températures de base et différentes fonctions de température 
"""
#%%

"""
fonction température1
"""

#%%
"""
T0=500, l'agorithme diverge 
"""
tournee_opt,tournee = tournee_recuit_sim(coords,50000,500, voisin3, proba,temperature1,init=calcule_tournee_glouton,quiet=False)
util.affiche_tournee(tournee_opt)
#%%
"""
T0=100, l'agorithme diverge 
"""
tournee_opt,tournee = tournee_recuit_sim(coords,50000,100, voisin3, proba,temperature1,init=calcule_tournee_glouton,quiet=False)
util.affiche_tournee(tournee_opt)
#%%
"""
T0=5, l'agorithme converge
"""

tournee_opt,tournee = tournee_recuit_sim(coords,50000,5, voisin3, proba,temperature1,init=calcule_tournee_glouton,quiet=False)
util.affiche_tournee(tournee_opt)

#%%

"""
fonction température2
"""

#%%
"""
T0=500, l'agorithme diverge 
"""
tournee_opt,tournee = tournee_recuit_sim(coords,50000,500, voisin3, proba,temperature2,init=calcule_tournee_glouton,quiet=False)
util.affiche_tournee(tournee_opt)
#%%
"""
T0=100, l'agorithme diverge 
"""
tournee_opt,tournee = tournee_recuit_sim(coords,50000,100, voisin3, proba,temperature2,init=calcule_tournee_glouton,quiet=False)
util.affiche_tournee(tournee_opt)
#%%
"""
T0=5, l'agorithme converge
"""

tournee_opt,tournee = tournee_recuit_sim(coords,50000,5, voisin3, proba,temperature2,init=calcule_tournee_glouton,quiet=False)
util.affiche_tournee(tournee_opt)

#%%

"""
Avec différente fonction de voisinage
"""


#%%

"""
Voisin1: Prend deux point au hasard puis les echanges
"""

tournee_opt,tournee = tournee_recuit_sim(coords,50000,5, voisin1, proba,temperature2,init=calcule_tournee_glouton,quiet=False)
util.affiche_tournee(tournee_opt)
#%%

"""
Voisin2: Prend un point au hasard puis l'échange avec son voisin
"""

tournee_opt,tournee = tournee_recuit_sim(coords,50000,5, voisin2, proba,temperature2,init=calcule_tournee_glouton,quiet=False)
util.affiche_tournee(tournee_opt)
#%%

"""
Voisin3: Prend deux indice au hasard puis inverse le sens de parcours entre ces deux indices
"""

tournee_opt,tournee = tournee_recuit_sim(coords,50000,5, voisin3, proba,temperature2,init=calcule_tournee_glouton,quiet=False)
util.affiche_tournee(tournee_opt)
#%%

"""
Voisin4: Prend un fenetre de trois point situé au hasard dans la tournee et la mélange de facons aléatoire
"""

tournee_opt,tournee = tournee_recuit_sim(coords,50000,5, voisin4, proba,temperature2,init=calcule_tournee_glouton,quiet=False)
util.affiche_tournee(tournee_opt)

#%%

"""
Algorithme de recuit simulé avec paramètres optimaux 
"""
tournee_opt,tournee = tournee_recuit_sim(coords,70000,8, voisin3, proba,temperature2,init=calcule_tournee_glouton,quiet=False)
tournee_opt=optim1(tournee_opt,10,1,quiet=False)
util.affiche_tournee(tournee_opt)
        
            
            
    
#Bon courage pour la correction
    
    