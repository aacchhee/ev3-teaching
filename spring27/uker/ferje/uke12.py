from verktoy.overfart import les_kode

kode = "1100"
bonde, ulv, geit, kaal = les_kode(kode)
print("Bondens bit etter en tur", 1 - int(bonde))
