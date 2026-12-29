"""C1 · Lag to anslag fra første sensor. Velg forsøk A eller B."""
from les import les, np, plt

kilde = "sim"
kontroll = False
forsok = "A"
dt = 0.0125  # s i beregningen
n = 72      # antall intervaller mellom sensorene


def profil(navn):
    d = les(kilde, navn)
    velg = d["forsok"] == forsok
    t = d["tid_s"][velg]
    hvit, svart = d["hvit_pct"][velg], d["svart_pct"][velg]
    if len(t) < 3 or np.any(np.diff(t) <= 0) or np.any(hvit <= svart):
        raise ValueError("Sjekk tidene og kalibreringen.")
    u = (hvit - d["lys_pct"][velg])/(hvit - svart)
    return t, u, d["avstand_mm"][velg][0]


t, s1, L = profil("C1")
# Finn midttiden for hvert svart merke, uten å ta med den grå toppen.
svart = np.where(s1 > 0.9)[0]
grupper = np.split(svart, np.where(np.diff(svart) > 1)[0]+1)
if len(grupper) != 2 or min(map(len, grupper)) < 3:
    raise ValueError("Finn to tydelige referanser. Sjekk terskel og målefrekvens.")
t1, t2 = [np.mean(t[g]) for g in grupper]
c = 30/(t2-t1)  # mm/s
print("Merketider (s)", t1, t2, "Fart (mm/s)", c)

dx = L/n
nu = c*dt/dx
if not 0 < nu <= 1:
    raise ValueError("Krev 0 < c*dt/dx ≤ 1. Sjekk avstand og tidssteg.")
print("Couranttall", nu)
tid = np.arange(t[0], t[-1]+L/c, dt)
forskjovet = np.interp(tid-L/c, t, s1, left=0)
# Hvitt papir før mønsteret og etter siste målte hvite felt.
inn = np.interp(tid, t, s1, right=0)
u = np.zeros(n+1)
u[0] = inn[0]
ut = np.zeros(len(tid))
for k in range(1, len(tid)):
    ny = u.copy()
    ny[0] = inn[k]
    ny[1:] = (1-nu)*u[1:] + nu*u[:-1]
    u = ny
    ut[k] = u[-1]

plt.plot(t, s1, ":", label="Første sensor")
plt.plot(tid, forskjovet, label="Tidsforskyvning")
plt.plot(tid, ut, label="Oppstrøms")
if kontroll:
    tk, s2, _ = profil("C1_kontroll")
    plt.plot(tk, s2, ".", label="Andre sensor")
plt.xlabel("Tid (s)")
plt.ylabel("Mørkhet")
plt.legend()
plt.show()
