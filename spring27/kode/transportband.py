from papirbane import vis_transport

kilde = "raa"
kontroll = False
forsok = "A"
dt = 0.0125  # s i beregningen
n = 72       # antall intervaller mellom sensorene
merkegrense = 0.90
breddegrense = 0.35

# For egne målinger
filer = {"A": "", "B": ""}
avstand_mm = None
kalibrering = None  # ((svart3, hvitt3), (svart4, hvitt4))
vindu = None        # (fra_s, til3_s, til4_s)


def flytt(u, inn, nu):
    ny = u.copy()
    ny[0] = inn
    ny[1:] = (1-nu)*u[1:] + nu*u[:-1]
    return ny


resultat = vis_transport(kilde, forsok, kontroll, dt, n, merkegrense, breddegrense,
                         filer, avstand_mm, kalibrering, vindu, flytt)
