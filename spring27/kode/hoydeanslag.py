from terreng import les_kart, vis_naboer, vis_kontroll

kilde = "raa"
kontroll = False
kart = les_kart(kilde, kontroll=kontroll)

if kontroll:
    vis_kontroll(kart)
else:
    vis_naboer(kart, 2, 6)
