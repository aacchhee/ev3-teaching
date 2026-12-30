from piksler import vis_bilde

kilde = "raa"
kontroll = False
forsok = "ark1"
venstre = 0  # 0 eller 6
steg = 1

# For egne målinger
filer = {"ark1": "", "ark2": ""}
null = None     # (B, C) i første rute
trinn = None    # (grader per kolonne, grader per rad)


def nabosnitt(u, i, j):
    vannrett = u[j, i-1] + u[j, i+1]
    loddrett = u[j-1, i] + u[j+1, i]
    return (vannrett + loddrett) / 4


resultat = vis_bilde(kilde, forsok, venstre, steg, kontroll, filer, null, trinn,
                     nabosnitt)
