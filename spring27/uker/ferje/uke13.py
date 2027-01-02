from verktoy.overfart import vis_rutetabell
from maalinger import maalinger

periode_v = 12  # minutter mellom ankomster for ferje 1
start = 10      # første ankomst for ferje 2
resultat = vis_rutetabell(maalinger, periode_v, start)
