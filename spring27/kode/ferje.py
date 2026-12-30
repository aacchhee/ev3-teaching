from overfart import vis_logg, les_kode

kilde = "raa"
resultat = vis_logg(kilde)

kode = "1100"
bonde, ulv, geit, kaal = les_kode(kode)
print("Bonde og ulv på samme side?", bonde == ulv)
