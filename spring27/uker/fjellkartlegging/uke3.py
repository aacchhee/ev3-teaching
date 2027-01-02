from verktoy.terreng import les_kart, vis_naboer, vis_kontroll
from maalinger import maalinger

kontroll = False
kart = les_kart(maalinger, kontroll=kontroll)

if kontroll:
    vis_kontroll(kart)
else:
    vis_naboer(kart, 2, 6)
