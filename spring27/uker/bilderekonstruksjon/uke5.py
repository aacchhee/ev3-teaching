from verktoy.piksler import vis_bilde
from maalinger import maalinger

forsok = "ark1"
venstre = 0
steg = 1

def nabosnitt(u, i, j):
    vannrett = u[j, i-1] + u[j, i+1]
    loddrett = u[j-1, i] + u[j+1, i]
    return (vannrett + loddrett) / 4

resultat = vis_bilde(maalinger, forsok, venstre, steg, nabosnitt)
