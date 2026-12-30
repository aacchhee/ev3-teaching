from overfart import vis_logg

kilde = "raa"
p, q = True, False
kontroll = False

def forslag(p, q):
    # Bevisst feil i en tenkt delregel. Bare til sannhetstabellen.
    return p or q

print("Forslag", forslag(p, q))
if kontroll:
    resultat = vis_logg(kilde, kontroll)
