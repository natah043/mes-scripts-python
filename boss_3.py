# -*- coding: utf-8 -*-
"""
Created on Sat Nov 28 23:24:29 2026

@author: ASUS
"""

# -*- coding: utf -*-

#saisie à la console d'un prix HT
pht = float(input("prix HT : "))

#code produit
code = int(input("code de produit : "))

#action conditionnelle
if (code == 1):
    taxe = pht * 0.055
    pttc = pht + taxe
else:
    pttc = pht * 1.2

#affichage avec transtypage
print(f"prix TTC : {pttc:.2f} ") 

#pour bloquer la fermeture de la console
input("pause..")

