"""Innlesing, kart og tabeller til Fjellkartlegging."""
from les import les, med_maalinger, np, plt, ruter, vis
from stopp import skann

avstand = 100
hull = {(3, 7), (4, 8), (2, 9)}
stier = {
    "A": [(1,1), (2,2), (3,3), (4,4), (5,5), (6,6), (7,7), (8,8), (9,9)],
    "B": [(1,1), (2,1), (3,1), (4,1), (5,1), (6,2), (7,3), (8,4),
          (9,5), (9,6), (9,7), (9,8), (9,9)]
}


@med_maalinger(lambda graatrapp: dict(fil="kart", graatrapp=graatrapp))
def les_kart(kilde="raa", *, fil="", null=None, trinn=None, graatrapp=None, kontroll=False):
    """Les høydene i meter. Hold kontrollmålingene atskilt fra arbeidskartet."""
    if kilde == "egen":
        if np.shape(graatrapp) != (5,) or not np.all(np.isfinite(graatrapp)):
            raise ValueError("Skriv fem lysverdier fra gråtrappa.")
        lysverdier = graatrapp
        meter = np.arange(5) * 100
    else:
        skala = les("sim", "fjellkartlegging_skala")
        lysverdier, meter = skala["lys_pct"], skala["moh"]
    if not (0 <= min(lysverdier) < max(lysverdier) <= 100 and np.all(np.diff(lysverdier) > 0)):
        raise ValueError("Sorter etter høyde og sjekk gråtrappa.")

    if kilde == "sim":
        navn = "fjellkartlegging_kontroll" if kontroll else "fjellkartlegging"
        lys = ruter(les(kilde, navn), "ark1")
    else:
        lys = skann(kilde, "fjellkartlegging", "ark1", fil, null, trinn, kontroll)
    if np.nanmin(lys) < min(lysverdier) or np.nanmax(lys) > max(lysverdier):
        raise ValueError("Måling utenfor gråtrappa.")
    if not kontroll and np.nanmin(lys) == np.nanmax(lys):
        raise ValueError("Alle rutene har samme lysverdi. Sjekk kartarket og sensor 3.")
    kart = np.interp(lys, lysverdier, meter)
    punkter = np.isfinite(kart) if kontroll else np.isnan(kart)
    if {(x, y) for y, x in np.argwhere(punkter)} != hull:
        raise ValueError("Sjekk at akkurat de tre kontrollpunktene er skilt ut.")
    return kart


def tegn_kart(kart, nivaaer, kilde):
    """Tegn begge stiene med samme målestokk på aksene."""
    if not isinstance(nivaaer, int) or not 1 <= nivaaer <= 100:
        raise ValueError("Velg et helt antall nivåer fra 1 til 100.")
    akse = np.arange(11) * avstand
    X, Y = np.meshgrid(akse, akse)
    plt.figure()
    linjer = np.linspace(np.nanmin(kart), np.nanmax(kart), nivaaer + 2)[1:-1]
    plt.clabel(plt.contour(X, Y, kart, levels=linjer), fmt="%.1f")
    for navn, sti in stier.items():
        x, y = np.array(sti).T * avstand
        plt.plot(x, y, "o-", label="Sti " + navn)
    plt.scatter(900, 900, marker="s", label="Hytte")
    x, y = np.array(sorted(hull)).T * avstand
    plt.scatter(x, y, marker="x", color="black", label="Skjult punkt")
    plt.axis("equal")
    plt.xlabel("x (m)")
    plt.ylabel("y (m)")
    plt.legend()
    flate = plt.figure().add_subplot(projection="3d")
    flate.plot_surface(X, Y, kart, cmap="terrain")
    flate.set(xlabel="x (m)", ylabel="y (m)", zlabel="Høyde (m)")
    vis(kilde, "Fjellkartlegging")


def gradient(kart, x, y):
    if not (1 <= x <= 9 and 1 <= y <= 9):
        raise ValueError("Velg en kolonne og en rad fra 1 til 9.")
    gx = (kart[y, x+1] - kart[y, x-1]) / (2*avstand)
    gy = (kart[y+1, x] - kart[y-1, x]) / (2*avstand)
    if not np.isfinite([kart[y, x], gx, gy]).all():
        raise ValueError("Velg et punkt der vi kjenner både høyden og fire naboer.")
    return gx, gy


def vis_naboer(kart, kolonne, rad):
    gx, gy = gradient(kart, kolonne, rad)
    print("Høyder i meter. Punktet deres ligger i midten.")
    print(kart[rad-1:rad+2, kolonne-1:kolonne+2].round(2))
    print("Gradient (m/m)", round(gx, 4), round(gy, 4))


def vis_stier(kart):
    for navn, sti in stier.items():
        print("Sti", navn, "fra (i, j)   a (m)   b (m)    gx      gy    høydeforskjell (m)")
        for (x, y), (p, q) in zip(sti, sti[1:]):
            a, b = (p-x)*avstand, (q-y)*avstand
            sx, sy = gradient(kart, x, y)
            print((x, y), a, b, round(sx, 4), round(sy, 4), round(kart[q, p]-kart[y, x], 2))


def vis_kontroll(kart):
    for x, y in sorted(hull):
        print("Kontroll (m) i", (x, y), round(kart[y, x], 2))
