"""B1a · Et treff er en hel rekke punkter under terskelen."""
from les import les, np, plt, vis
from varme import jevnt, glatt, sammenlign
from kjore import stripe

kilde = "raa"
omkrets_mm = None
fortegn = (1, 1)
# Ett par per ark. For hvert spor oppgis (fil, mm til nullmerket).
ark = [(("", None), ("", None)), (("", None), ("", None))]
kontroll = False
steg = 2
terskel = 46  # prosent
r = 0.25
h = 2         # mm

print("Ark", 1+int(kontroll), "steg (mm)", h, "glatting", steg, "terskel (%)", terskel)
if kilde == "sim":
    d = les(kilde, "B1a_kontroll" if kontroll else "B1a")
elif kilde == "egen":
    filer = [fil for par in ark[:1+int(kontroll)] for fil, merke in par]
    if len(set(filer)) != len(filer):
        raise ValueError("Bruk et eget opptak per spor og ark.")


def spor(navn):
    if kilde != "sim":
        fil, merke = ark[int(kontroll)][int(navn == "smuss")]
        return stripe(kilde, kontroll, navn, fil, merke, omkrets_mm, fortegn, h)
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
vis(kilde, "B1a · nytt ark" if kontroll else "B1a · øving")
