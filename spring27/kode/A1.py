"""A1 · Kart med to digitale stier. Hver rute er 100 m i terrenget."""
from les import les, np, plt

kilde = "sim"
kontroll = False
avstand = 100
skala = les(kilde, "A1_skala")
if not np.all(np.diff(skala["lys_pct"]) > 0):
    raise ValueError("Sorter etter høyde og sjekk gråtrappa.")


def kart(navn):
    d = les(kilde, navn)
    lys = d["lys_pct"]
    trinn = skala["lys_pct"]
    if min(lys) < min(trinn) or max(lys) > max(trinn):
        raise ValueError("Måling utenfor gråtrappa.")
    z = np.full((11, 11), np.nan)
    z[d["rad"].astype(int), d["kolonne"].astype(int)] = np.interp(lys, trinn, skala["moh"])
    return z


Z = kart("A1")
stier = {
    "A": [(1,1), (2,2), (3,3), (4,4), (5,5), (6,6), (7,7), (8,8), (9,9)],
    "B": [(1,1), (2,1), (3,1), (4,1), (5,1), (6,2), (7,3), (8,4),
          (9,5), (9,6), (9,7), (9,8), (9,9)]
}
akse = np.arange(11)*avstand
X, Y = np.meshgrid(akse, akse)
flate = plt.figure().add_subplot(projection="3d")
flate.plot_surface(X, Y, Z, cmap="terrain")
flate.set(xlabel="x (m)", ylabel="y (m)", zlabel="Høyde (m)")
plt.figure()
plt.clabel(plt.contour(X, Y, Z, levels=9))
for navn, sti in stier.items():
    x, y = np.array(sti).T * avstand
    plt.plot(x, y, "o-", label=navn)
plt.scatter(900, 900, marker="s", label="Hytte")
plt.axis("equal")
plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.legend()

i, j = 2, 2  # kolonne, rad
gx = (Z[j, i+1] - Z[j, i-1]) / (2*avstand)
gy = (Z[j+1, i] - Z[j-1, i]) / (2*avstand)
print("Høyde (m) og gradient (m/m)", Z[j, i], gx, gy)
if kontroll:
    K = kart("A1_kontroll")
    if np.any(np.isfinite(K) & np.isfinite(Z)):
        raise ValueError("Et kontrollpunkt er brukt i kartet.")
    print("Kontroll (m) i kolonne 3, rad 7", K[7, 3])
plt.show()
