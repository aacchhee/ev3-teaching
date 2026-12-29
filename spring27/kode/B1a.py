"""B1a · Et treff er en hel rekke punkter under terskelen."""
from les import les, np, plt
from varme import jevnt, glatt, sammenlign

kilde = "sim"
kontroll = False
steg = 2
terskel = 46  # prosent
r = 0.25
h = 2         # mm

d = les(kilde, "B1a_kontroll" if kontroll else "B1a")


def spor(navn):
    velg = d["forsok"] == navn
    return jevnt(d["x_mm"][velg], d["lys_pct"][velg], h)


def grenser(sted, signal):
    under = signal < terskel
    if under[0] or under[-1]:
        raise ValueError("Sjekk terskelen. Begge ender må være lyse.")
    start = sted[1:][under[1:] & ~under[:-1]]
    slutt = sted[:-1][under[:-1] & ~under[1:]]
    print("Første og siste punkt i hvert treff (mm)")
    for a, b in zip(start, slutt):
        print(a, b)
    if len(start) == 0:
        print("Ingen treff")


x, lys = spor("smuss")
xr, ren = spor("ren")
u = glatt(lys, r, steg)
print("Ren stripe")
grenser(xr, ren)
print("Stripe med smuss etter", steg, "steg")
grenser(x, u)
sammenlign(lys, r, steg, "prosentpoeng")

plt.plot(xr, ren, "--", label="Ren")
plt.plot(x, lys, ".", label="Med smuss")
plt.plot(x, u, label="Glattet")
plt.axhline(terskel, color="grey", label="Terskel")
plt.xlabel("Sted (mm)")
plt.ylabel("Reflektert lys (%)")
plt.title(f"{'Kontroll' if kontroll else 'Øving'} · {steg} steg · terskel {terskel} %")
plt.legend()
plt.show()
