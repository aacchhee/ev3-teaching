from overfart import vis_ferje

kilde = "raa"
uke = 10
kontroll = False    # prøvelogg i uke 11
kode = "1100"       # uke 10 og 12, rekkefølge BUGK
p, q = True, False  # én rad i sannhetstabellen i uke 11
periode_v = 12      # uke 13, ruteminutter
start = 10          # uke 13, første ankomst for ferje 2

# For egne målinger
farger = {}
proever = []           # (fil, liste med hendelser)
kontrollproever = []
tomtur = ""
rundturer = 6  # ved egne manuelle målinger, minst to

def forslag(p, q):
    # Bevisst feil i en tenkt delregel. Bare til sannhetstabellen.
    return p or q

resultat = vis_ferje(uke, kilde, forslag, kontroll, kode, p, q, periode_v, start,
                     farger, proever, kontrollproever, tomtur, rundturer)
