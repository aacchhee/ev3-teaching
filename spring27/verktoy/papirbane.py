"""Transportbånd · Lag to anslag fra første sensor. Velg forsøk A eller B."""
from les import les, med_maalinger, np, plt, vis
from opptak import hent, maal


def flytt(u, inn, nu):
    ny = u.copy()
    ny[0] = inn
    ny[1:] = (1-nu)*u[1:] + nu*u[:-1]
    return ny


def sjekk_mating(d, forsok):
    """Kontroller kursprogrammet før vi viser noen av lysmålingene."""
    for felt in ("C_deg", "v_fart", "v_godkjent"):
        if felt not in d:
            raise ValueError(f"Mangler {felt}. Registrer med robotprogrammet til prosjektet og behold målevalgene.")
    tid = d["elapsed_ms"]
    status = d["v_godkjent"]
    fart = d["v_fart"]
    ventet = {"A": 10, "B": 20}[forsok]
    if (len(tid) < 4 or tid[0] != 0 or not np.isnan(status[0]) or not np.isnan(fart[0])
            or not np.all(status[-2:] == 1)):
        raise ValueError("Mangler start eller godkjent slutt. Ta vare på hele opptaket.")
    kjent = status[~np.isnan(status)]
    if (kjent[0] != 0 or not np.isin(kjent, [0, 1]).all() or np.any(np.diff(kjent) < 0)
            or np.isnan(status[np.flatnonzero(np.isfinite(status))[0]:]).any()):
        raise ValueError("Ugyldig rekkefølge i godkjent. Sjekk originalfila.")
    if not np.all(fart[np.isfinite(status)] == ventet):
        raise ValueError(f"Forsøk {forsok} krever fart = {ventet}. Sjekk filnavnet.")
    grader = d["C_deg"]
    slutt = grader[tid >= tid[-1] - 300]
    if (not np.isfinite(grader).all() or grader[-1] - grader[0] < 225 * 9
            or len(slutt) < 3 or np.ptp(slutt) > 2):
        raise ValueError("Mangler full mating og sluttstopp. Behold hele opptaket.")


def maalevindu(d, avstand):
    """Bruk siste mating etter bekreftelsen, uten å se på kontrollsporet."""
    if "v_vei" not in d:
        raise ValueError("Velg også vei i opptaket eller oppgi vindu i sekunder.")
    vei = d["v_vei"]
    forste = np.flatnonzero(vei < 6)
    if not len(forste):
        raise ValueError("Finner ikke starten på matingen.")
    start = forste[-1] + 1
    tider = [start]
    # 178 mm under sensor 3 ved start. Gråfeltet slutter ved 274 mm.
    for mm in (102, 102 + avstand):
        treff = np.flatnonzero(vei[start:] >= mm)
        if not len(treff):
            raise ValueError("Finner ikke slutten på matingen. Sjekk sensoravstanden.")
        tider.append(start + treff[0])
    return d["tid_s"][tider]


def fra_notat(avstand_mm, sensor3, sensor4):
    return dict(filer={"A": "A", "B": "B"}, avstand_mm=avstand_mm, kalibrering=(sensor3, sensor4))


@med_maalinger(fra_notat)
def vis_transport(kilde, forsok, merkegrense=0.90, dt=None, n=72, breddegrense=0.35,
                  flytt=flytt, kontroll=False, *, filer=None, avstand_mm=None,
                  kalibrering=None, vindu=None):
    filer = {"A": "", "B": "", **(filer or {})}

    opptak = {}

    def opptaksprofil(port):
        if forsok not in ("A", "B"):
            raise ValueError("Velg A eller B.")
        if kilde == "egen" and filer["A"] and filer["A"] == filer["B"]:
            raise ValueError("Bruk egne opptak for de to hastighetene.")
        if not opptak:
            opptak.update(hent(kilde, "transportband_" + forsok, filer[forsok], "p3_light_pct", "p4_light_pct"))
            if kilde == "egen":
                sjekk_mating(opptak, forsok)
        d = opptak
        felt, ref, lengde = vindu, kalibrering, avstand_mm
        if kilde == "raa":
            felt = (0, 2.875 if forsok == "A" else 1.925, d["tid_s"][-1])
            ref, lengde = ((7, 80), (9, 74)), 72
        if kilde == "egen" and felt is None:
            felt = maalevindu(d, maal(lengde, "sensoravstand i mm"))
        if (np.shape(felt) != (3,) or np.shape(ref) != (2, 2)
                or not np.isfinite(felt).all() or not np.isfinite(ref).all()
                or not felt[0] < felt[1] < felt[2]):
            raise ValueError("Fyll inn tidsvindu og begge kalibreringene.")
        svart, hvit = ref[port-3]
        print("Forsøk", forsok, "sensor", port, "svart og hvitt (%)", svart, hvit)
        if not 0 <= svart < hvit <= 100:
            raise ValueError("Sjekk svart og hvitt på sensor " + str(port))
        t = d["tid_s"]
        valgt = (t >= felt[0]) & (t <= felt[port-2])
        if sum(valgt) < 6 or felt[0] < t[0] or felt[port-2] > t[-1]:
            raise ValueError("Sjekk tidsvinduet mot opptaket.")
        dt_ms = np.diff(d["elapsed_ms"][valgt])
        print("Faktisk tidssteg i ms, minste og største", min(dt_ms), max(dt_ms))
        if max(dt_ms) > 2 * np.median(dt_ms):
            raise ValueError("Tidshull i opptaket. Velg et komplett forsøk.")
        lys = d[f"p{port}_light_pct"][valgt]
        signal = (hvit - lys)/(hvit - svart)
        if kilde == "egen":
            # Sjekk også kontrollsporet uten å vise svaret før prediksjonen.
            if not np.isfinite(lys).all() or min(lys) < 0 or max(lys) > 100:
                raise ValueError("Ugyldig lysmåling. Sjekk begge spor.")
            merker(t[valgt], signal, stille=True)
        return t[valgt], signal, maal(lengde, "sensoravstand i mm")

    def profil(navn):
        if kilde != "sim":
            return opptaksprofil(3 if navn == "transportband" else 4)
        d = les(kilde, navn)
        velg = d["forsok"] == forsok
        t = d["tid_s"][velg]
        hvit, svart = d["hvit_pct"][velg], d["svart_pct"][velg]
        if len(t) < 3 or np.any(np.diff(t) <= 0) or np.any(hvit <= svart):
            raise ValueError("Sjekk tidene og kalibreringen.")
        u = (hvit - d["lys_pct"][velg])/(hvit - svart)
        return t, u, d["avstand_mm"][velg][0]

    # Finn midttiden for hvert svart merke, uten å ta med den grå toppen.
    def merker(tid, signal, stille=False):
        svart = np.where(signal > merkegrense)[0]
        grupper = np.split(svart, np.where(np.diff(svart) > 1)[0]+1)
        if len(grupper) != 2 or min(map(len, grupper)) < 3:
            raise ValueError("Finn to tydelige referanser med minst tre målinger hver.")
        if signal[0] > 0.2 or signal[-1] > 0.2:
            raise ValueError("Sjekk at målingen begynner og slutter på hvitt.")
        if stille:
            # Unngå å telle den fallende kanten av merke 2 som en grå topp.
            avstand_tid = np.mean(tid[grupper[1]]) - np.mean(tid[grupper[0]])
            etter = signal[tid >= np.mean(tid[grupper[1]]) + avstand_tid / 3]
            hvitt = np.flatnonzero(etter <= 0.2)
            if (len(hvitt) < 2 or np.count_nonzero(etter[hvitt[0]+1:hvitt[-1]] > 0.2) < 2):
                raise ValueError("Begge spor må vise to svarte merker, hvitt, en grå topp og hvitt igjen.")
        else:
            print("Antall målinger på hvert referansemerke", *map(len, grupper))
        return [np.mean(tid[g]) for g in grupper]

    t, s1, L = profil("transportband")
    if kilde == "egen":
        kontrollspor = profil("transportband_kontroll")
    t1, t2 = merker(t, s1)
    c = 30/(t2-t1)  # mm/s
    print("Senter av de svarte merkene (s)", round(t1, 4), round(t2, 4))
    print("Fart (mm/s)", round(c, 2), "Avstand (mm)", L)

    if dt is None:
        plt.figure()
        plt.plot(t, s1, ".-", label="Sensor 3")
        plt.axhline(merkegrense, color="grey", linestyle=":", label="Grense for svart")
        plt.xlabel("Tid (s)")
        plt.ylabel("Mørkhet")
        plt.legend()
        vis(kilde, "Transportbånd · " + forsok)
        return dict(t=t, s1=s1, c=c, merker=merker)

    if n < 1 or L <= 0:
        raise ValueError("Avstand og antall intervaller må være positive.")
    dx = L/n
    nu = c*dt/dx
    if not 0 < nu <= 1:
        raise ValueError("Krev 0 < c*dt/dx ≤ 1. Sjekk avstand og tidssteg.")
    print("Couranttall", round(nu, 4))
    tid = np.arange(t[0], t[-1]+L/c, dt)
    forskjovet = np.interp(tid-L/c, t, s1, left=0)
    # Hvitt papir før mønsteret og etter siste målte hvite felt.
    inn = np.interp(tid, t, s1, right=0)
    u = np.zeros(n+1)
    u[0] = inn[0]
    ut = np.zeros(len(tid))
    for k in range(1, len(tid)):
        u = flytt(u, inn[k], nu)
        ut[k] = u[-1]

    # På arket er det hvitt mellom merke 2 og gråfeltet.
    # Start avlesningen 10 mm etter midten av merke 2.
    start = t2 + 10/c

    def les_topp(navn, tid, signal, fra):
        velg = tid >= fra
        t_felt, u_felt = tid[velg], signal[velg]
        print(navn)
        if len(t_felt) < 3:
            print("For kort opptak. Kontroller tidsvinduet.")
            return
        topp = np.argmax(u_felt)
        print("Tid (s) og mørkhet ved toppen", round(t_felt[topp], 4), round(u_felt[topp], 3))
        over = np.where(u_felt > breddegrense)[0]
        if len(over) < 2 or over[0] == 0 or over[-1] == len(u_felt)-1 or np.any(np.diff(over) > 1):
            print("Ingen entydig bredde. Sjekk grensen, tidsvinduet og grafen.")
            return
        print("Første og siste tid over grensen (s)", round(t_felt[over[0]], 4), round(t_felt[over[-1]], 4))

    fig, (innlop, utlop) = plt.subplots(2, 1, figsize=(8, 7), constrained_layout=True)
    innlop.plot(t, s1, ".-", label="Sensor 3")
    innlop.axvline(start, color="grey", linestyle="--", label="Les gråfeltet til høyre")
    innlop.set_title(f"Forsøk {forsok} · hele innløpet")
    les_topp("Sensor 3", t, s1, start)

    fra = start + L/c
    utlop.plot(tid, forskjovet, label="Tidsforskyvning")
    utlop.plot(tid, ut, label="Oppstrøms")
    les_topp("Tidsforskyvning", tid, forskjovet, fra)
    les_topp("Oppstrøms", tid, ut, fra)
    if kontroll:
        tk, s2, _ = kontrollspor if kilde == "egen" else profil("transportband_kontroll")
        merker(tk, s2)
        utlop.plot(tk, s2, ".", label="Sensor 4")
        les_topp("Sensor 4", tk, s2, fra)
    utlop.set_xlim(left=fra)
    utlop.set_title(f"Ved sensor 4 · gråfeltet · beregningssteg {dt} s")
    for akse in (innlop, utlop):
        akse.axhline(breddegrense, color="grey", linestyle=":")
        akse.set_xlabel("Tid (s)")
        akse.set_ylabel("Mørkhet")
        akse.legend()
    vis(kilde, "Transportbånd · " + forsok)
    svar = dict(t=t, s1=s1, ut=ut, c=c, merker=merker)
    if kontroll:
        svar.update(tk=tk, s2=s2)
    return svar
