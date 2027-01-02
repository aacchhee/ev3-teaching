from verktoy.overfart import vis_logg
from maalinger import maalinger

p, q = True, False
kontroll = False

def forslag(p, q):
    # Bevisst feil i en tenkt delregel. Bare til sannhetstabellen.
    return p or q

print("Forslag", forslag(p, q))
if kontroll:
    resultat = vis_logg(maalinger, kontroll)
