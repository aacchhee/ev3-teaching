"""B1a · Se etter sammenhengende partier under terskelen."""
from les import les, np, plt
from varme import jevnt, glatt

kilde = "sim"
kontroll = False
r, steg, terskel = 0.25, 2, 46
h = 2  # mm
d = les(kilde, "B1a_kontroll" if kontroll else "B1a")


def spor(navn):
    velg = d["forsok"] == navn
    return jevnt(d["x_mm"][velg], d["lys_pct"][velg], h)


x, lys = spor("smuss")
xr, ren = spor("ren")
u = glatt(lys, r, steg)
under = u < terskel
if under[0] or under[-1]:
    raise ValueError("Velg en serie med lyst papir i begge ender.")
print("Start på treff (mm)", x[1:][under[1:] & ~under[:-1]])
print("Slutt på treff (mm)", x[:-1][under[:-1] & ~under[1:]])
plt.plot(xr, ren, "--", label="Ren")
plt.plot(x, lys, ".", label="Med smuss")
plt.plot(x, u, label="Glattet")
plt.axhline(terskel, color="grey", label="Terskel")
plt.xlabel("Sted (mm)")
plt.ylabel("Reflektert lys (%)")
plt.legend()
plt.show()
