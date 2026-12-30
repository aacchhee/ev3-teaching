from striper import vis_striper
from varme import glatt

kilde = "raa"
kontroll = False
steg = 2
terskel = 46  # prosent
r = 0.25
h = 2         # mm

# For egne målinger
omkrets_mm = None
fortegn = (1, 1)
# Ett par per ark. For hvert spor oppgis (fil, mm til nullmerket).
ark = [(("", None), ("", None)), (("", None), ("", None))]

resultat = vis_striper(kilde, kontroll, steg, terskel, r, h, ark, omkrets_mm, fortegn)
