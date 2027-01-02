"""Merker og smuss · Et treff er en hel rekke punkter under terskelen."""
from les import les, med_maalinger, np, plt, vis
from varme import jevnt, glatt, sammenlign
from kjore import stripe


def fra_notat(omkrets_mm, start_mm):
    """Ett rent og ett tilsmusset spor per ark. Det nye arket i uke 6 har navn som starter med ny_."""
    return dict(omkrets_mm=omkrets_mm,
                ark=[((ark + "ren", start_mm), (ark + "smuss", start_mm)) for ark in ("", "ny_")])


@med_maalinger(fra_notat)
def vis_striper(kilde, steg=None, terskel=46, r=0.25, h=2, kontroll=False, *,
                ark=(), omkrets_mm=None, fortegn=(1, 1)):
    if kilde == "egen" and len(ark) <= int(kontroll):
        raise ValueError("Legg inn et par med rent og skittent spor for hvert ark.")
    if steg is not None:
        print("Ark", 1+int(kontroll), "steg (mm)", h, "glatting", steg, "terskel (%)", terskel)
    if kilde == "sim":
        d = les(kilde, "merker_og_smuss_kontroll" if kontroll else "merker_og_smuss")
    elif kilde == "egen":
        filer = [fil for par in ark[:1+int(kontroll)] for fil, merke in par]
        if len(set(filer)) != len(filer):
            raise ValueError("Bruk et eget opptak per spor og ark.")

    def spor(navn):
        if kilde != "sim":
            fil, merke = ark[int(kontroll)][int(navn == "smuss")] if kilde == "egen" else ("", 0)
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

    print("Ren stripe")
    grenser(xr, ren)

    plt.plot(xr, ren, "--", label="Ren")
    plt.plot(x, lys, ".", label="Med smuss")
    if steg is None:
        plt.xlabel("Sted (mm)")
        plt.ylabel("Reflektert lys (%)")
        plt.legend()
        vis(kilde, "Merker og smuss · to spor")
        return dict(x=x, lys=lys, xr=xr, ren=ren)
    u = glatt(lys, r, steg)
    print("Stripe med smuss etter", steg, "steg")
    grenser(x, u)
    sammenlign(lys, r, steg, "prosentpoeng")
    plt.plot(x, u, label="Glattet")
    plt.axhline(terskel, color="grey", label="Terskel")
    plt.xlabel("Sted (mm)")
    plt.ylabel("Reflektert lys (%)")
    plt.title(f"{'Kontroll' if kontroll else 'Øving'} · {steg} steg · terskel {terskel} %")
    plt.legend()
    vis(kilde, "Merker og smuss · nytt ark" if kontroll else "Merker og smuss · øving")
    return dict(x=x, xr=xr, u=u, ren=ren)
