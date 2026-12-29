"""A1 · Kart med to digitale stier. Hver rute er 100 m i terrenget."""
from les import les, np, plt, vis, ruter

from stopp import skann

kilde = "raa"
fil = ""
null = None       # (B, C) ved (0, 0)
trinn = None      # (grader per kolonne, grader per rad)
graatrapp = None  # fem lysverdier i prosent
kontroll = False
nivaaer = 9
i, j = 2, 2      # kolonne, rad
vis_stier = False
avstand = 100
if kilde == "egen":
    if graatrapp is None or len(graatrapp) != 5 or not np.all(np.isfinite(graatrapp)):
        raise ValueError("Skriv fem lysverdier fra gråtrappa.")
    skala = dict(lys_pct=graatrapp, moh=np.arange(5)*100)
else:
    skala = les("sim", "A1_skala")
if not (0 <= min(skala["lys_pct"]) < max(skala["lys_pct"]) <= 100 and np.all(np.diff(skala["lys_pct"]) > 0)):
    raise ValueError("Sorter etter høyde og sjekk gråtrappa.")


def kart(navn):
    if kilde == "sim":
        lys = ruter(les(kilde, navn), "ark1")
    else:
        lys = skann(kilde, "A1", "ark1", fil, null, trinn, navn == "A1_kontroll")
    lysverdier = skala["lys_pct"]
    if np.nanmin(lys) < min(lysverdier) or np.nanmax(lys) > max(lysverdier):
        raise ValueError("Måling utenfor gråtrappa.")
    return np.interp(lys, lysverdier, skala["moh"])


Z = kart("A1")
hull = {(3, 7), (4, 8), (2, 9)}
if {(x, y) for y, x in np.argwhere(np.isnan(Z))} != hull:
    raise ValueError("Hold bare de tre avtalte kontrollpunktene utenfor ark1.")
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
plt.clabel(plt.contour(X, Y, Z, levels=nivaaer))
for navn, sti in stier.items():
    x, y = np.array(sti).T * avstand
    plt.plot(x, y, "o-", label=navn)
plt.scatter(900, 900, marker="s", label="Hytte")
x, y = np.array(sorted(hull)).T * avstand
plt.scatter(x, y, marker="x", color="black", label="Skjult punkt")
plt.axis("equal")
plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.legend()


def gradient(x, y):
    gx = (Z[y, x+1] - Z[y, x-1]) / (2*avstand)
    gy = (Z[y+1, x] - Z[y-1, x]) / (2*avstand)
    return gx, gy


if not (1 <= i <= 9 and 1 <= j <= 9) or not np.isfinite([Z[j, i], *gradient(i, j)]).all():
    raise ValueError("Velg et indre punkt der vi kjenner både høyden og fire naboer.")
print("Høyde i meter. Punktet deres ligger i midten av disse ni rutene.")
print(Z[j-1:j+2, i-1:i+2].round(2))
gx, gy = gradient(i, j)
print("Gradient (m/m)", round(gx, 4), round(gy, 4))

if vis_stier:
    for navn, sti in stier.items():
        print("Sti", navn, "fra (i, j)   a (m)   b (m)    gx      gy    høydeforskjell (m)")
        for (x, y), (p, q) in zip(sti, sti[1:]):
            a, b = (p-x)*avstand, (q-y)*avstand
            sx, sy = gradient(x, y)
            print((x, y), a, b, round(sx, 4), round(sy, 4), round(Z[q, p]-Z[y, x], 2))

if kontroll:
    K = kart("A1_kontroll")
    if not np.array_equal(np.isfinite(K), np.isnan(Z)):
        raise ValueError("Kontrollfila skal inneholde akkurat de tre skjulte punktene.")
    for x, y in sorted(hull):
        print("Kontroll (m) i", (x, y), round(K[y, x], 2))
vis(kilde, "A1 · ark 1")
