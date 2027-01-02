from verktoy.striper import vis_striper
from maalinger import maalinger

steg = 2
terskel = 46  # prosent
r = 0.25
h = 2         # mm
kontroll = False
resultat = vis_striper(maalinger, steg, terskel, r, h, kontroll)
