"""C1 · Lag to anslag fra første sensor. Velg forsøk A eller B."""
from les import les, np, plt

kilde = "sim"
kontroll = False
forsok = "A"
dt = 0.0125  # s i beregningen
n = 72       # antall intervaller mellom sensorene
merkegrense = 0.90
breddegrense = 0.35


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
svart = np.where(s1 > merkegrense)[0]
grupper = np.split(svart, np.where(np.diff(svart) > 1)[0]+1)
if len(grupper) != 2 or min(map(len, grupper)) < 3:
    raise ValueError("Finn to tydelige referanser. Sjekk terskel og målefrekvens.")
t1, t2 = [np.mean(t[g]) for g in grupper]
c = 30/(t2-t1)  # mm/s
print("Senter av de svarte merkene (s)", round(t1, 4), round(t2, 4))
print("Fart (mm/s)", round(c, 2), "Avstand (mm)", L)

if n < 1 or L <= 0:
    raise ValueError("Avstand og antall intervaller må være positive.")
dx = L/n
nu = c*dt/dx
if not 0 < nu <= 1:
    raise ValueError("Krev 0 < c*dt/dx ≤ 1. Sjekk avstand og tidssteg.")
print("Couranttall", round(nu, 4))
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

# På arket er det hvitt mellom merke 2 og gråfeltet.
# Start avlesningen 10 mm etter midten av merke 2.
start = t2 + 10/c


def les_topp(navn, tid, signal, fra):
    velg = tid >= fra
    t_felt, u_felt = tid[velg], signal[velg]
    print(navn)
    if len(t_felt) < 3:
        print("For kort opptak. Kontroller tidsvinduet.")
        return
    topp = np.argmax(u_felt)
    print("Tid (s) og mørkhet ved toppen", round(t_felt[topp], 4), round(u_felt[topp], 3))
    over = np.where(u_felt > breddegrense)[0]
    if len(over) < 2 or over[0] == 0 or over[-1] == len(u_felt)-1 or np.any(np.diff(over) > 1):
        print("Ingen entydig bredde. Sjekk grensen, tidsvinduet og grafen.")
        return
    print("Første og siste tid over grensen (s)", round(t_felt[over[0]], 4), round(t_felt[over[-1]], 4))


fig, (innlop, utlop) = plt.subplots(2, 1, figsize=(8, 7), constrained_layout=True)
innlop.plot(t, s1, ".-", label="Sensor 3")
innlop.axvline(start, color="grey", linestyle="--", label="Les gråfeltet til høyre")
innlop.set_title(f"Forsøk {forsok} · hele innløpet")
les_topp("Sensor 3", t, s1, start)

fra = start + L/c
utlop.plot(tid, forskjovet, label="Tidsforskyvning")
utlop.plot(tid, ut, label="Oppstrøms")
les_topp("Tidsforskyvning", tid, forskjovet, fra)
les_topp("Oppstrøms", tid, ut, fra)
if kontroll:
    tk, s2, _ = profil("C1_kontroll")
    utlop.plot(tk, s2, ".", label="Sensor 4")
    les_topp("Sensor 4", tk, s2, fra)
utlop.set_xlim(left=fra)
utlop.set_title(f"Ved sensor 4 · gråfeltet · beregningssteg {dt} s")
for akse in (innlop, utlop):
    akse.axhline(breddegrense, color="grey", linestyle=":")
    akse.set_xlabel("Tid (s)")
    akse.set_ylabel("Mørkhet")
    akse.legend()
plt.show()
