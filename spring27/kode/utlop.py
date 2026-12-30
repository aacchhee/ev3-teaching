from papirbane import vis_transport

kilde = "raa"
forsok = "A"
merkegrense = 0.90
dt = 0.0125  # sekunder
n = 72       # intervaller mellom sensorene
breddegrense = 0.35
kontroll = False
resultat = vis_transport(kilde, forsok, merkegrense, dt, n, breddegrense, kontroll=kontroll)
