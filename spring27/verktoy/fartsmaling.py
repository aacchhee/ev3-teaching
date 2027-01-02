"""Robotens fart · Sammenlign endringene mellom de samme tidspunktene."""
from les import les, med_maalinger, np, plt, vis
from varme import jevnt, glatt, sammenlign
from opptak import bil, hent, filsti


@med_maalinger(lambda omkrets_mm: dict(omkrets_mm=omkrets_mm, tur1="tur1", tur2="tur2"))
def vis_fart(kilde, fra_s, til_s, steg=None, r=0.25, h=0.05, kontroll=False, fart=None,
             *, tur1="", tur2="", omkrets_mm=None, fortegn=(-1, -1), periode_ms=50, del_s=None):
    nr = 2 if kontroll else 1
    if kilde == "sim":
        d = les("sim", "robotens_fart_kontroll" if kontroll else "robotens_fart")
        b, c = -d["B_grad"], -d["C_grad"]
    else:
        fil = tur2 if kontroll else tur1
        if kontroll and kilde == "egen" and tur1 and filsti(tur1).samefile(filsti(tur2)):
            raise ValueError("Bruk en annen tur til kontrollen.")
        opptak = hent(kilde, f"robotens_fart_{nr}", fil, "p4_range_mm", "B_deg", "C_deg")
        if "v_fase" in opptak:
            fase = opptak["v_fase"]
            kjent = fase[np.isfinite(fase)]
            if (not len(kjent) or not np.array_equal(np.unique(kjent), [0, 1, 2, 3, 4])
                    or np.any(np.diff(kjent) < 0) or fase[-1] != 4):
                raise ValueError("Avbrutt tur eller ufullstendig faserekke. Behold originalen.")
        tid = opptak["elapsed_ms"]
        bremser = [(ms, felt) for ms, kode, felt in opptak["merker"] if kode == 4]
        if bremser:
            ms, felt = bremser[0]
            if len(bremser) != 1 or not tid[0] < ms < tid[-1] or felt.get("v_fase", 4) != 4:
                raise ValueError("Sjekk bremsemerket og slutten av opptaket.")
            if "v_fase" in opptak and (np.any(fase[tid < ms] == 4) or np.any(fase[tid > ms] != 4)):
                raise ValueError("Fase og bremsemerke stemmer ikke overens.")
            print("Bremsekommando (s)", ms / 1000, "Sjekk når hjulene faktisk stopper.")
        for port in ("B_deg", "C_deg"):
            vinkel = opptak[port]
            if len(tid) < 7 or np.ptp(vinkel[:3]) > 1 or np.ptp(vinkel[-3:]) > 1:
                raise ValueError("Ta med ro før start og etter bremsing på begge hjul.")
        if kilde == "raa":
            d = bil(opptak, 176, del_s=del_s)
        else:
            d = bil(opptak, omkrets_mm, fortegn, periode_ms, del_s)
        b, c = d["B_grad"], d["C_grad"]
        if bremser and not d["tid_s"][0] < ms / 1000 < d["tid_s"][-1]:
            raise ValueError("Ta med bremsekommandoen i utsnittet.")

    if steg is not None:
        print("Omkrets (mm), h (s), r og antall steg", np.ravel(d["omkrets_mm"])[0], h, r, steg)
    # Begge vinkler er nå positive bort fra veggen.
    hjul = d["omkrets_mm"] * (b + c) / 720
    print("Første punkt (s, mm, mm fra hjul)", d["tid_s"][0], d["avstand_mm"][0], hjul[0])
    i = (d["tid_s"] >= fra_s) & (d["tid_s"] < til_s)
    print("Målinger og ulike avstander i utsnittet", sum(i), len(np.unique(d["avstand_mm"][i])))
    if steg is None:
        print("Tid (s)   Avstand (mm)   B og C (grader siden start)")
        for rad in zip(d["tid_s"][i], d["avstand_mm"][i], b[i], c[i]):
            print("{:7g}{:12g}{:12g}{:8g}".format(*rad))
    t, s = jevnt(d["tid_s"], d["avstand_mm"], h)
    sh = np.interp(t, d["tid_s"], hjul)
    if steg is None:
        midt = (t[1:] + t[:-1])/2
        fig, (pos, graf) = plt.subplots(2, 1, sharex=True, figsize=(8, 7), constrained_layout=True)
        pos.plot(d["tid_s"], d["avstand_mm"], ".-", label="Målt ved veggen")
        pos.set_ylabel("Avstand (mm)")
        graf.plot(midt, np.diff(s)/h, ".-", label="Fart fra ultralyd")
        graf.plot(midt, np.diff(sh)/h, label="Fart fra hjul")
        graf.set_xlabel("Tid (s)")
        graf.set_ylabel("Fart bort fra veggen (mm/s)")
        if not i.any():
            print("Flytt utsnittet inn på turen med fra_s og til_s.")
        for akse in (pos, graf):
            akse.axvspan(fra_s, til_s, color="grey", alpha=0.15)
            akse.legend()
        vis(kilde, "Robotens fart · første tur")
        return dict(t=t, s=s, sh=sh, midt=midt)
    if fart is None:
        def fart(avstand, h):
            return np.diff(avstand) / h
    u = glatt(s, r, steg)
    midt = (t[1:] + t[:-1])/2
    v = fart(u, h)
    vh = fart(sh, h)

    # Samme intervaller for begge målemetoder.
    feil = abs(v - vh)
    utsnitt = (midt >= fra_s) & (midt < til_s)
    if len(feil) <= 4:
        raise ValueError("For få intervaller. Sjekk h og lengden på turen.")
    print("Gjennomsnittlig absolutt avvik uten de to ytterste intervallene i hver ende (mm/s)")
    print(round(np.mean(feil[2:-2]), 2))
    if utsnitt.any():
        print("Gjennomsnittlig absolutt avvik i utsnittet (mm/s)", round(np.mean(feil[utsnitt]), 2))
    else:
        print("Flytt utsnittet inn på turen med fra_s og til_s.")
    sammenlign(s, r, steg, "mm")

    fig, (pos, graf) = plt.subplots(2, 1, sharex=True, figsize=(8, 7), constrained_layout=True)
    pos.plot(d["tid_s"], d["avstand_mm"], ".", label="Målt ved veggen")
    pos.plot(t, u, label="Etter glatting")
    pos.set_ylabel("Avstand (mm)")
    pos.set_title(f"{'Kontrolltur' if kontroll else 'Første tur'} · {kilde} · {steg} steg")
    pos.legend()
    graf.plot(midt, np.diff(s)/h, ".", label="Rå avstand")
    graf.plot(midt, v, label="Glattet avstand")
    graf.plot(midt, vh, label="Hjul")
    for akse in (pos, graf):
        if utsnitt.any():
            akse.axvspan(fra_s, til_s, color="grey", alpha=0.15)
    graf.set_xlabel("Tid (s)")
    graf.set_ylabel("Fart bort fra veggen (mm/s)")
    graf.legend()
    vis(kilde, f"Robotens fart · tur {nr}")
    return dict(t=t, s=s, sh=sh, u=u, midt=midt, v=v, vh=vh, feil=feil)
