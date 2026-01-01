import random
from math import *

def sum(a, b):
    return a + b

def substraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b != 0:
        return a / b
    else:
        return "Erreur : division par zéro"

def puissance(a, b):
    return a ** b

def puissance_(a, b):
    nombre = a
    puissance = 1
    while puissance < b:
        nombre = nombre*a
        puissance = puissance+1
    return int(nombre)

def racine(a):
    return sqrt(a)

def factoriel(a):
    if (a == 1):
        return 1
    return int(factoriel(a-1) * a)

def factoriel_(a):
    nombre = 1
    nombre_de_factoriel = 1
    while nombre_de_factoriel <= a:
        nombre = nombre*nombre_de_factoriel
        nombre_de_factoriel = nombre_de_factoriel+1
    return int(nombre)

def plus_grand(a, b):
    if a>b:
        return a
    else:
        return b

def plus_petit(a, b):
    if a<b:
        return b
    else:
        return a

def P_direct(a, b, negatif):
    if negatif == False:
        return sqrt((a**2)+(b**2))
    if negatif == True:
        return sqrt((a**2)-(b**2))

def P_con_reci(a, b, c):
    if (a**2) + (b**2) == c**2:
        return True
    else:
        return False

def nombre_premier(a):
    diviseur = 2
    liste = créer_liste(a)
    while a/2 > diviseur:
        if a / diviseur in liste:
            return False
        diviseur += 1
    return True

def créer_liste(a):
    ajout = 1
    liste = []
    while ajout < a:
        liste.append(ajout)
        ajout += 1
    return liste


def pgcd(a, b): #a est le plus grand et b le plus petit
    resultat = a-b
    if resultat == 0:
        return a
    liste = [a, b, resultat]
    liste.sort()
    return pgcd(liste[1], liste[0])

def ppcm(a, b):
    fac_a = factorisation(a)
    fac_b = factorisation(b)
    print(fac_a)
    print(fac_b)
    nombre = 2
    ppcm = 1
    while nombre < a:
        print(f"nombre = {nombre}")
        print(f"fac_a = {fac_a.count(nombre)}")
        print(f"fac_b = {fac_b.count(nombre)}")
        if fac_a.count(nombre) < fac_b.count(nombre) and (fac_a.count(nombre) != 0 or fac_b.count(nombre) != 0):
            ppcm = ppcm * nombre ** fac_b.count(nombre)
            print("b")
            print(ppcm)
        elif fac_a.count(nombre) > fac_b.count(nombre) and (fac_a.count(nombre) != 0 or fac_b.count(nombre) != 0):
            ppcm = ppcm * nombre ** fac_a.count(nombre)
            print("a")
            print(ppcm)
        else:
            print("pas de modif")
        nombre += 1
    return ppcm


def factorisation(a):
    diviseur = 2
    liste = créer_liste(a)
    facteur = []
    nombre = a
    while diviseur < nombre:
        if nombre_premier(diviseur) == True:
            while a/diviseur in liste:
                a = a/diviseur
                facteur.append(diviseur)
        diviseur +=1
    return facteur

def nombre_parfait(a):
    return "bouge toi le cul il faut que tu le fasse"
