from verktoy.terreng import les_kart, tegn_kart
from maalinger import maalinger

kart = les_kart(maalinger)

kolonne = 2
rad = 2
hoyde = kart[rad, kolonne]
print("Høyde i meter", round(hoyde, 1))

nivaaer = 9
tegn_kart(kart, nivaaer, maalinger)
