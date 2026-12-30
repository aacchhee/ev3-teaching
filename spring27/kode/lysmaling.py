"""Lysfølger · Sveip og lysflate. Alle vinkler er sensorvinkler."""
from les import les, np, plt, vis
from stopp import lysflate


def vis_lys(kilde, i, j, kontroll, prove, filer, null, forhold, maal):
    sving = range(-40, 41, 10)
    vipp = range(-30, 31, 10)
    if kilde == "egen" and isinstance(null, dict):
        forhold = (-3, 5)
        sving = range(-60, 61, 15)
        vipp = [-40, -26.67, -13.33, 0, 13.33, 26.67, 40]
    if kilde == "sim":
        d = les(kilde, "lysfolger")
    else:
        d = lysflate(kilde, filer, null, forhold, sving, vipp)
    a, b, lys = d["alfa_grad"], d["beta_grad"], d["lys_pct"]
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

    nett = d["forsok"] == "nett"
    if kontroll and not nett.any():
        raise ValueError("Legg inn nettet fra uke 2 før kontrollen.")
    if nett.any():
        alfa, kolonner = np.unique(a[nett], return_inverse=True)
        beta, rader = np.unique(b[nett], return_inverse=True)
        I = np.full((len(beta), len(alfa)), np.nan)
        I[rader, kolonner] = lys[nett]
        if not np.isfinite(I).all() or nett.sum() != I.size:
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
            if kilde == "sim":
                k = les(kilde, "lysfolger_kontroll")
            else:
                k = lysflate(kilde, filer, null, forhold, sving, vipp, prove, maal)
            valg = k["forsok"] == prove
            if valg.sum() != 2:
                raise ValueError("Velg et steg med én rad før og én etter.")
            if (k["alfa_grad"][valg][0], k["beta_grad"][valg][0]) != (alfa[i], beta[j]):
                raise ValueError("Velg samme startpunkt i lysnettet som i kontrollfila.")
            print("Sving (°), vipp (°) og lys (%) – først før, så etter")
            for rad in zip(k["alfa_grad"][valg], k["beta_grad"][valg], k["lys_pct"][valg]):
                print(*rad)
    vis(kilde, "Lysfølger · sveip")
    return dict(lys=lys, I=I if nett.any() else None, k=k if kontroll else None)
