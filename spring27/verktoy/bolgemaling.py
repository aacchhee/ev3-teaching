"""Bølgepuls og stående bølger · Bildetelling. Bestem farten før dere viser modellen."""
from les import les, med_maalinger, np, plt, vis
from opptak import hent, maal, avsluttet


def puls(bilder_s, skala, lengde_m, utreise, retur, **_):
    return dict(bilder_s=bilder_s, skala=skala, lengde_m=lengde_m, utreise=utreise, retur=retur)


def staaende(knuteskala, knuter_px, telling, lengde_m, **_):
    return dict(lengde_m=lengde_m, knuteskala=knuteskala, knuter_px=knuter_px, telling=telling)


@med_maalinger(puls)
def vis_bolger(kilde, kontroll=False, vis_modell=False, *, bilder_s=None, skala=None,
               lengde_m=None, utreise=(), retur=()):
    def video(navn, observasjoner):
        if kilde in ("sim", "raa"):
            d = les("sim", navn)
        elif kilde == "egen":
            rader = np.asarray(observasjoner, dtype=float)
            if rader.ndim != 2 or rader.shape[1] != 3 or not len(rader):
                raise ValueError(f"Fyll inn bilde, sted og utslag for hver rad i {navn}.")
            print("EGEN VIDEO", navn)
            bilde, sted, utslag = rader.T
            en = np.ones(len(bilde))
            d = dict(bilde=bilde, x_px=sted, utslag_px=utslag,
                     fps=en*maal(bilder_s, "bilder/s"), px_per_m=en*maal(skala, "skala"),
                     lengde_m=en*maal(lengde_m, "lengde i m"))
        else:
            raise ValueError("Velg kilde og fyll inn observasjonene fra videoen.")
        if (not np.isfinite([d["bilde"], d["x_px"], d["utslag_px"]]).all()
                or np.any(d["bilde"] < 0) or np.any(d["bilde"] % 1) or np.any(np.diff(d["bilde"]) <= 0)):
            raise ValueError("Sjekk pikselverdier og hele, stigende bildenummer fra 0 og oppover.")
        if np.any(d["x_px"] < 0) or np.any(d["x_px"] > d["lengde_m"] * d["px_per_m"]):
            raise ValueError("Stedet må være på snora. Sjekk nullpunkt, målestokk og lengde.")
        return d

    d = video("bolger", utreise)
    fps = d["fps"][0]
    if fps <= 0 or not np.all(d["fps"] == fps):
        raise ValueError("Sjekk opptaksfrekvensen.")
    if len(d["bilde"]) < 2 or np.any(d["px_per_m"] <= 0):
        raise ValueError("Bruk minst to bilder og positiv lengdeskala.")
    x = d["x_px"]/d["px_per_m"]
    t = d["bilde"]/fps
    L = d["lengde_m"][0]
    if x[0] >= x[-1] or np.any(np.diff(x) < 0):
        raise ValueError("Følg samme topp fra A mot B på vei ut.")
    if kontroll:
        k = video("bolger_kontroll", retur)
        if not np.all(k["fps"] == fps) or k["bilde"][0] <= d["bilde"][-1]:
            raise ValueError("Bruk samme opptak på vei ut og tilbake.")
        tilbake = k["x_px"]/k["px_per_m"]
        if np.any(np.diff(tilbake) > 0) or not np.isclose(tilbake, x[-1]).any():
            raise ValueError("Følg returen mot venstre og ta med passeringen ved samme merke B.")

    def vis_bilder(serie):
        print("Bilde   Tid (s)   Sted (piksler)   Sted (m)   Utslag (piksler)")
        for bilde, px, skala, utslag in zip(serie["bilde"], serie["x_px"], serie["px_per_m"], serie["utslag_px"]):
            print(f"{bilde:5g}{bilde/fps:10.3f}{px:17g}{px/skala:11.3f}{utslag:19g}")

    print("Ut · bilder/s", fps, "Piksler/m", d["px_per_m"][0], "Snorlengde (m)", L)
    vis_bilder(d)
    plt.figure()
    plt.plot(t, x, "o-", label="Ut")
    if kontroll:
        plt.plot(k["bilde"]/k["fps"], tilbake, "x", label="Retur")
        print("Retur")
        vis_bilder(k)
    plt.xlabel("Tid i opptaket (s)")
    plt.ylabel("Sted langs snora (m)")
    plt.legend()

    def puls(c, L, merke, bredde, fortegn):
        """Kort puls mot høyre. Faste ender og Couranttall 1."""
        if c <= 0 or not 0 < bredde < min(merke, L-merke):
            raise ValueError("Sjekk fart, lengde, merke og pulsbredde.")
        sted = np.linspace(0, L, 221)
        dx = sted[1]
        dt = dx/c
        j = np.argmin(abs(sted-merke))
        # To profiler med én rutes forskyvning gir starthastigheten.
        u = fortegn * np.maximum(0, 1-abs(sted-merke)/bredde)
        forrige = fortegn * np.maximum(0, 1-abs(sted-merke+dx)/bredde)
        tider = np.arange(0, 2*L/c, dt)
        ved_merke = []
        for tid in tider:
            ved_merke.append(u[j])
            ny = np.zeros_like(u)
            ny[1:-1] = u[:-2] + u[2:] - forrige[1:-1]
            forrige, u = u, ny
        return tider, ved_merke

    if vis_modell:
        c = (x[-1]-x[0])/(t[-1]-t[0])
        fortegn = np.sign(d["utslag_px"][-1])
        if not fortegn:
            raise ValueError("Modellen trenger et målbart utslag ved B på vei ut.")
        tid, signal = puls(c, L, x[-1], 0.08, fortegn)
        plt.figure()
        plt.plot(t[-1]+tid, signal)
        plt.axhline(0, color="grey", linewidth=0.7)
        plt.title("Modell · utslag ved B over tid")
        plt.xlabel("Tid i opptaket (s)")
        plt.ylabel("Relativt utslag ved siste merke")
    vis(kilde, "Bølgepuls og stående bølger")
    svar = dict(x=x, t=t)
    if vis_modell:
        svar["signal"] = signal
    return svar


@med_maalinger(staaende)
def vis_knuter(kilde, *, lengde_m=None, knuter_px=(), knuteskala=None, telling=None, motorfil="",
               port="A_deg", veiv_per_runde=None, motortider=None, bekreftet=False):
    if kilde == "egen":
        knuter = np.asarray(knuter_px, dtype=float)
        if (knuter.ndim != 1 or len(knuter) < 2 or not np.isfinite(knuter).all()
                or np.any(knuter < 0) or np.any(np.diff(knuter) <= 0)):
            raise ValueError("Oppgi minst to naboknuter fra venstre mot høyre, målt fra nullpunktet.")
        steder = knuter / maal(knuteskala, "knuteskala")
        if lengde_m is not None:
            ende = maal(lengde_m, "lengde i m") * knuteskala
            if knuter[-1] > ende + 1:
                raise ValueError("En knute ligger utenfor snora. Sjekk nullpunkt, lengde og knuteskala.")
            if knuter[-1] < ende - 1:
                print("Sjekk at det faste festet er siste knute. Forventet posisjon (px)", round(ende, 1))
        if np.shape(telling) != (4,):
            raise ValueError("Oppgi første og siste bilde, bilder per sekund og antall veivrunder.")
        start, slutt, frekvens, antall = telling
        if any(not isinstance(tall, (int, float, np.number)) or not np.isfinite(tall) for tall in telling):
            raise ValueError("Fyll inn alle fire tallene i telling.")
        if antall % 1:
            raise ValueError("Tell hele veivrunder mellom to vendinger i samme retning.")
        if start < 0 or start % 1 or slutt % 1:
            raise ValueError("Bruk hele bildenummer fra 0 og oppover.")
        varighet = maal(slutt-start, "bildeintervaller") / maal(frekvens, "bilder/s")
        f_video = maal(antall, "veivrunder") / varighet
        print("EGEN VIDEO", antall, "veivrunder på", round(varighet, 4), "s")
    elif kilde in ("raa", "sim"):
        knuter = les("sim", "bolger_knuter")
        steder = knuter["x_px"]/knuter["px_per_m"]
        notat = les("sim", "bolger_telling")
        varighet = np.diff(notat["bilde"])[0] / notat["fps"][0]
        print("Fra bilde", *notat["bilde"].astype(int), "ved", notat["fps"][0], "bilder/s ·",
              np.diff(notat["veivrunder"])[0], "veivrunder")
        f_video = np.diff(notat["veivrunder"])[0] / varighet
        motortider = notat["tid_s"]
        veiv_per_runde = notat["veiv_per_motorrunde"][0]
        bekreftet = True
    else:
        raise ValueError('Velg "egen", "raa" eller "sim".')
    print("Knuter (m)", steder, "Frekvens fra video (Hz)", f_video)
    if kilde != "egen" or motorfil:
        if not bekreftet or motortider is None:
            raise ValueError("Bekreft begge endepunkter mot video før sammenligning.")
        if kilde == "sim":
            motor = les("sim", "bolger_motor")
            tm, v = motor["tid_s"], motor["motor_grad"]
        else:
            motor = hent(kilde, "bolger_motor", motorfil, port)
            if "v_ferdig" in motor or "v_fase" in motor or motor["merker"]:
                avsluttet(motor)
                if (port != "A_deg" or veiv_per_runde != 3 or "v_fase" not in motor
                        or motor["v_fase"][-1] != 2 or np.any(motor["v_fase"] == 3)
                        or [kode for _, kode, _ in motor["merker"]] != [1, 2]
                        or not any(abs(motor[port][-1]-motor[port][0]-120*n) <= 2 for n in range(12, 17))):
                    raise ValueError("Sjekk A, utveksling, antall runder, start og brems.")
            tm, v = motor["tid_s"], motor[port]
        a, b = motortider
        if not (tm[0] <= a < b <= tm[-1]) or not np.isclose(b-a, varighet, rtol=0, atol=0.001):
            raise ValueError("Bruk samme tidsrom i video og motorlogg.")
        if not np.isin([a, b], tm).all():
            raise ValueError("Velg to målte tidspunkter i motorloggen.")
        valgt = (tm >= a) & (tm <= b)
        runder = abs(v[valgt][-1] - v[valgt][0])/360
        f_motor = runder * maal(veiv_per_runde, "utveksling") / (b-a)
        print("Veivrunder per motorrunde", veiv_per_runde)
        print("Motorgrader ved start og slutt", v[valgt][0], v[valgt][-1])
        print("Frekvens fra motor (Hz)", f_motor)
        plt.figure()
        plt.plot(tm[valgt], v[valgt], "o-")
        plt.xlabel("Tid i vinkelopptaket (s)")
        plt.ylabel("Motorvinkel (grader)")
    vis(kilde, "Stående bølger")
    svar = dict(steder=steder, f_video=f_video)
    if kilde != "egen" or motorfil:
        svar["f_motor"] = f_motor
    return svar
