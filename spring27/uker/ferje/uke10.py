from verktoy.overfart import vis_logg, les_kode
from maalinger import maalinger

resultat = vis_logg(maalinger)

kode = "1100"
bonde, ulv, geit, kaal = les_kode(kode)
print("Bonde og ulv på samme side?", bonde == ulv)
