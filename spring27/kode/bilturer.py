"""Kjørelengde · Hver rad beskriver én avsluttet tur."""
from les import les, np, plt, vis
from kjore import turserie


def vis_turer(kilde, hjulavstand=None, fast_tid=None, kontroll=False, *,
              turer=(), nye_turer=(), omkrets_mm=None, fortegn=(-1, -1)):
    if kilde == "sim":
        d = les(kilde, "kjorelengde")
    else:
        d = turserie(kilde, False, turer, omkrets_mm, fortegn)
    p, t = d["paadrag_pct"], d["varighet_s"]
    if np.any(d["start_mm"] >= 2550) or np.any(d["slutt_mm"] >= 2550):
        raise ValueError("Kontroller ekkoet før beregning.")
    s = d["slutt_mm"] - d["start_mm"]
    if hjulavstand is not None:
        # I eksemplet teller begge motorene ned når bilen rygger.
        hjul = hjulavstand(d["omkrets_mm"], d["B_grad"], d["C_grad"])
        print("Tur, pådrag (%), tid (s), ultralyd, hjul og målebånd (mm)")
        for rad in zip(d["forsok"], p, t, s, np.round(hjul, 1), d["baand_mm"]):
            print(*rad)

        return dict(hjul=hjul, s=s)

    P, T = np.unique(p), np.unique(t)
    if len(P) != 3 or len(T) != 3:
        raise ValueError("Bruk tre pådrag og tre varigheter.")
    if np.sum((p == P[1]) & (t == T[1])) < 3:
        raise ValueError("Gjenta midtkombinasjonen til dere har minst tre turer.")
    print("Kolonner er pådrag (%)", P, "og rader er tid (s)", T)
    S = np.zeros((len(T), len(P)))
    for j, tid in enumerate(T):
        for i, verdi in enumerate(P):
            utvalg = (t == tid) & (p == verdi)
            if not utvalg.any():
                raise ValueError("Mangler en kombinasjon.")
            S[j, i] = np.mean(s[utvalg])
    print("Gjennomsnittlig kjørelengde (mm)")
    print(S.round(2))
    if fast_tid is not None:
        X, Y = np.meshgrid(P, T)
        flate = plt.figure().add_subplot(projection="3d")
        flate.plot_surface(X, Y, S, cmap="viridis")
        flate.set(xlabel="Pådrag (%)", ylabel="Varighet (s)", zlabel="Lengde (mm)")
        plt.figure()
        if fast_tid:
            plt.plot(P, S[1, :], "o-")
            plt.xlabel("Pådrag (%)")
            plt.title(f"Varighet {T[1]} s")
        else:
            plt.plot(T, S[:, 1], "o-")
            plt.xlabel("Varighet (s)")
            plt.title(f"Pådrag {P[1]} %")
        plt.ylabel("Lengde (mm)")
        vis(kilde, "Kjørelengde · turserie")
    if kontroll:
        if kilde == "sim":
            k = les(kilde, "kjorelengde_kontroll")
        else:
            k = turserie(kilde, True, nye_turer, omkrets_mm, fortegn)
        if len(k["forsok"]) < 2 or set(d["forsok"]) & set(k["forsok"]):
            raise ValueError("Bruk to nye turer til kontroll.")
        if np.any(k["start_mm"] >= 2550) or np.any(k["slutt_mm"] >= 2550):
            raise ValueError("Kontroller ekkoet i den nye serien.")
        print("Ny tur, pådrag (%), tid (s), ultralyd og målebånd (mm)")
        for rad in zip(k["forsok"], k["paadrag_pct"], k["varighet_s"],
                       k["slutt_mm"] - k["start_mm"], k["baand_mm"]):
            print(*rad)
    return dict(S=S, k=k if kontroll else None)
