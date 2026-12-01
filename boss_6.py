# -*- coding: utf-8 -*-
"""
Created on Sun Nov 29 00:29:57 2026

@author: ASUS
"""

# -*- coding: utf -*-

#valeur limite
n = int(input("n : "))

#initialisation
sommePaire = 0
sommeTotale = 0

#effectuer la somme
i = 1
while (i <= n):
    #somme si valeur paire
    if (i % 2 == 0):
        sommePaire = sommePaire + i
    #somme toujours, paire ou pas
    sommeTotale = sommeTotale + i
    #incrémentation
    i = i + 1
print(f"somme des valeurs paires : {sommePaire} ") 
print(f"somme totale : {sommeTotale}") 