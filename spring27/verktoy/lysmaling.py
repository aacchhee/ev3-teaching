"""Lysfølger · Sveip og lysflate. Alle vinkler er sensorvinkler."""
from les import les, med_maalinger, np, plt, vis
from opptak import hent
from stopp import lysflate


FILER = {"sveip1": "ut", "sveip2": "tilbake", "nett": "nett", "steg": "steg"}


def _lysdata(kilde, filer, null, forhold, *, sveip=False, prove=None, maal=None):
    if kilde == "sim":
        return les(kilde, "lysfolger_kontroll" if prove else "lysfolger")
    sving = range(-40, 41, 10)
    vipp = range(-30, 31, 10)
    if kilde == "egen" and prove and maal is None:
        d = hent(kilde, "", (filer or {}).get("steg", ""))
        if any(k not in d or not np.isfinite(d[k][-1]) for k in ("v_a0", "v_b0", "v_a1", "v_b1")):
            raise ValueError("Ta med a0, b0, a1 og b1 i opptaket av kontrollsteget.")
        maal = [(d["v_a0"][-1], d["v_b0"][-1]), (d["v_a1"][-1], d["v_b1"][-1])]
    if kilde == "egen" and forhold is None:
        forhold = (-3, 5)
        sving = range(-60, 61, 15)
        vipp = [-40, -26.67, -13.33, 0, 13.33, 26.67, 40]
    return lysflate(kilde, filer or {}, null, forhold, sving, vipp, prove, maal, sveip=sveip)


@med_maalinger(lambda: dict(filer=FILER))
def vis_sveip(kilde, *, filer=None, null=None, forhold=None):
    d = _lysdata(kilde, filer, null, forhold, sveip=True)
    a, lys = d["alfa_grad"], d["lys_pct"]
    plt.figure()
    for navn in ("sveip1", "sveip2"):
        velg = d["forsok"] == navn
        if not velg.any():
            raise ValueError("Mangler " + navn)
        print(navn, "– sving (grader) og lys (%)")
        for vinkel, verdi in sorted(zip(a[velg], lys[velg])):
            print(vinkel, verdi)
        plt.plot(a[velg], lys[velg], "o-", label=navn)
    plt.xlabel("Sving (grader)")
    plt.ylabel("Omgivelseslys (%)")
    plt.legend()

    vis(kilde, "Lysfølger · sveip")
    return dict(lys=lys[d["forsok"] != "nett"])


@med_maalinger(lambda: dict(filer=FILER))
def vis_lys(kilde, i, j, prove=None, kontroll=False, *, filer=None, null=None, forhold=None, maal=None):
    d = _lysdata(kilde, filer, null, forhold)
    nett = d["forsok"] == "nett"
    a, b, lys = d["alfa_grad"][nett], d["beta_grad"][nett], d["lys_pct"][nett]
    if not len(lys):
        raise ValueError("Mangler lysnettet.")
    alfa, kolonner = np.unique(a, return_inverse=True)
    beta, rader = np.unique(b, return_inverse=True)
    I = np.full((len(beta), len(alfa)), np.nan)
    I[rader, kolonner] = lys
    if not np.isfinite(I).all() or len(lys) != I.size:
        raise ValueError("Sjekk at hver retning har én verdi i nettet.")
    X, Y = np.meshgrid(alfa, beta)
    flate = plt.figure().add_subplot(projection="3d")
    flate.plot_surface(X, Y, I, cmap="viridis")
    flate.set(xlabel="Sving (°)", ylabel="Vipp (°)", zlabel="Lys (%)")
    plt.figure()
    plt.clabel(plt.contour(X, Y, I, levels=8))
    plt.xlabel("Sving (°)")
    plt.ylabel("Vipp (°)")
    if not (0 < i < len(alfa)-1 and 0 < j < len(beta)-1):
        raise ValueError("Velg en rad og kolonne med naboer på begge sider.")
    plt.scatter(alfa[i], beta[j], color="black")
    print("Svingvinkler (°)", alfa, "Vippevinkler (°)", beta)
    print("Punkt (°) og lys (%)", alfa[i], beta[j], I[j, i])
    print("Naboer langs svingaksen", I[j, i-1], I[j, i+1])
    print("Naboer langs vippeaksen", I[j-1, i], I[j+1, i])
    if kontroll:
        k = _lysdata(kilde, filer, null, forhold, prove=prove, maal=maal)
        valg = k["forsok"] == prove
        if valg.sum() != 2:
            raise ValueError("Velg et steg med én rad før og én etter.")
        # A2 bruker 40/3° per vippesteg. Nettet viser vinklene med to desimaler.
        start = (k["alfa_grad"][valg][0], k["beta_grad"][valg][0])
        if not np.allclose(start, (alfa[i], beta[j]), rtol=0, atol=0.01):
            raise ValueError("Velg samme startpunkt i lysnettet som i kontrollfila.")
        print("Sving (°), vipp (°) og lys (%) – først før, så etter")
        for rad in zip(k["alfa_grad"][valg], k["beta_grad"][valg], k["lys_pct"][valg]):
            print(*rad)
    vis(kilde, "Lysfølger · lysflate")
    return dict(lys=lys, I=I, k=k if kontroll else None)
