from verktoy.papirbane import vis_transport
from maalinger import maalinger

forsok = "A"
merkegrense = 0.90
dt = 0.0125  # sekunder
n = 72       # intervaller mellom sensorene
breddegrense = 0.35
kontroll = False
resultat = vis_transport(maalinger, forsok, merkegrense, dt, n, breddegrense, kontroll=kontroll)
