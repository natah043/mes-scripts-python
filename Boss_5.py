# -*- coding: utf-8 -*-
"""
Created on Sat Nov 28 23:54:40 2026

@author: ASUS
"""

# -*- coding: utf -*-

#valeur limite
n = int(input("n : "))

#initialisation
sommePaire = 0
sommeTotale = 0

#effectuer la somme
for i in range(1,n+1):
    #somme si valeur paire
    if (i % 2 == 0):
        sommePaire = sommePaire + i
    #on n'est plus dans le " if " ici
    #mais on est bien dans le " for "
    sommeTotale = sommeTotale + i

#on est sorti du " for " ici
#affichage avec transtypage
print(f"somme des valeurs paires : {sommePaire} ") 
print(f"somme totale : {sommeTotale}") 
