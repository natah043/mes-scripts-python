# -*- coding: utf-8 -*-
"""
Created on Sat Nov 28 23:42:07 2026

@author: ASUS
"""

# -*- coding: utf -*-

#saisie à la console d'un prix HT
pht = float(input("prix HT : "))

#code produit
code = int(input("code de produit : "))

#action conditionnelle
if (code == 1):
    pttc = pht * 1.055
elif (code == 2):
    pttc = pht * 1.1
else:
    pttc = pht * 1.2

#affichage avec transtypage
print(f"prix TTC : {pttc:.2f}") 

#pour bloquer la fermeture de la console
input("pause...")