"""Bilderekonstruksjon · Et utsnitt i hver av to skanninger. Rad før kolonne."""
from les import les, med_maalinger, np, plt, vis, ruter
from opptak import finnes, ulike_filer
from stopp import skann


@med_maalinger(lambda: dict(filer={ark: ark for ark in ("ark1", "ark2") if finnes(ark)}))
def vis_bilde(kilde, forsok, venstre, steg=None, nabosnitt=None, kontroll=False,
              *, filer=None, null=None, trinn=None):
    if venstre not in (0, 6) or forsok not in ("ark1", "ark2"):
        raise ValueError("Velg ark1 eller ark2 og venstre 0 eller 6.")
    filer = {"ark1": "", "ark2": "", **(filer or {})}
    if kilde == "egen":
        if not filer[forsok]:
            raise ValueError(f"Mangler opptaket {forsok}.")
        if filer["ark1"] and filer["ark2"]:
            ulike_filer(filer["ark1"], filer["ark2"])
        # Motortellerne kan starte på nye verdier når arket legges inn igjen.
        if isinstance(null, dict):
            null = null.get(forsok)
        if isinstance(trinn, dict):
            trinn = trinn.get(forsok)

    def utsnitt(navn):
        if kilde == "sim":
            ark = ruter(les(kilde, navn), forsok)
        else:
            ark = skann(kilde, "bilderekonstruksjon", forsok, filer[forsok],
                        null, trinn, navn == "bilderekonstruksjon_kontroll")
        return ark[3:8, venstre:venstre+5].copy()

    if steg is not None and steg < 1:
        raise ValueError("Velg minst ett steg.")
    rand = utsnitt("bilderekonstruksjon")
    indre = np.s_[1:4, 1:4]
    if not np.isnan(rand[indre]).all() or np.isfinite(rand).sum() != 16:
        raise ValueError("Behold bare de 16 randpunktene i utsnittet.")
    if steg is None:
        print("Målt lys (%). De ni tomme rutene er merket nan.")
        print(rand)
        tegn_bilder(kilde, forsok, venstre, [("Kjent (%)", rand)])
        return dict(rand=rand)
    if nabosnitt is None:
        def nabosnitt(u, i, j):
            vannrett = u[j, i-1] + u[j, i+1]
            loddrett = u[j-1, i] + u[j+1, i]
            return (vannrett + loddrett) / 4
    u = rand.copy()
    u[indre] = np.nanmean(rand)
    print("Start (%)", u, sep="\n")
    for k in range(steg):
        ny = u.copy()
        for j in range(1, 4):
            for i in range(1, 4):
                ny[j, i] = nabosnitt(u, i, j)
        endring = np.max(abs(ny-u))
        u = ny
    print("Etter", steg, "steg (%)", u.round(2), sep=" ")
    print("Største endring i siste steg (prosentpoeng)", endring)
    bilder = [("Kjent (%)", rand), ("Anslag (%)", u)]
    if kontroll:
        original = rand.copy()
        original[indre] = utsnitt("bilderekonstruksjon_kontroll")[indre]
        if not np.isfinite(original).all():
            raise ValueError("Ufullstendig kontroll.")
        print("Målt minus anslått i de ni rutene (prosentpoeng)")
        print((original[indre] - u[indre]).round(2))
        bilder += [("Original (%)", original), ("Målt − anslag (pp)", original-u)]
    tegn_bilder(kilde, forsok, venstre, bilder, steg)
    svar = dict(rand=rand, u=u)
    if kontroll:
        svar["original"] = original
    return svar


def tegn_bilder(kilde, forsok, venstre, bilder, steg=None):
    kolonner = min(2, len(bilder))
    rader = len(bilder) // kolonner
    fig, akser = plt.subplots(rader, kolonner, squeeze=False, figsize=(3.5*kolonner, 3.5*rader), constrained_layout=True)
    tittel = f"{forsok} · kolonne {venstre}–{venstre+4}"
    fig.suptitle(tittel if steg is None else f"{tittel} · {steg} steg")
    for ax, (navn, bilde) in zip(akser.flat, bilder):
        if "pp" in navn:
            p = ax.imshow(bilde, cmap="coolwarm", vmin=-50, vmax=50)
        else:
            graa = plt.get_cmap("gray").copy()
            graa.set_bad("skyblue")
            p = ax.imshow(bilde, cmap=graa, vmin=0, vmax=100)
        ax.set_xticks(range(5), range(venstre, venstre+5))
        ax.set_yticks(range(5), range(3, 8))
        ax.set_title(navn)
        fig.colorbar(p, ax=ax, shrink=0.6)
    vis(kilde, "Bilderekonstruksjon · " + forsok)
