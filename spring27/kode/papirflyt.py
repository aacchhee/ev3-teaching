from papirbane import vis_transport

kilde = "raa"
forsok = "A"
merkegrense = 0.90
dt = 0.0125  # sekunder
n = 72       # intervaller mellom sensorene
breddegrense = 0.35

def flytt(u, inn, nu):
    ny = u.copy()
    ny[0] = inn
    ny[1:] = (1-nu)*u[1:] + nu*u[:-1]
    return ny

resultat = vis_transport(kilde, forsok, merkegrense, dt, n, breddegrense, flytt)
