from terreng import les_kart, tegn_kart

kilde = "raa"
kart = les_kart(kilde)

kolonne = 2
rad = 2
hoyde = kart[rad, kolonne]
print("Høyde i meter", round(hoyde, 1))

nivaaer = 9
tegn_kart(kart, nivaaer, kilde)
