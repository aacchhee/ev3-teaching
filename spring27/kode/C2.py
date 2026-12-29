"""C2 · Bildetelling. Bestem farten før dere viser modellen."""
from les import les, np, plt

kilde = "sim"
kontroll = False
vis_modell = False
vis_knuter = False
d = les(kilde, "C2")
fps = d["fps"][0]
if fps <= 0 or not np.all(d["fps"] == fps) or np.any(np.diff(d["bilde"]) <= 0):
    raise ValueError("Sjekk opptaksfrekvens og bilderekkefølge.")
if len(d["bilde"]) < 2 or np.any(d["px_per_m"] <= 0):
    raise ValueError("Bruk minst to bilder og positiv lengdeskala.")
x = d["x_px"]/d["px_per_m"]
t = d["bilde"]/fps
L = d["lengde_m"][0]


def vis_bilder(serie):
    print("Bilde   Tid (s)   Sted (m)   Utslag (piksler)")
    for bilde, sted, utslag in zip(serie["bilde"], serie["x_px"]/serie["px_per_m"], serie["utslag_px"]):
        print(int(bilde), round(bilde/fps, 5), round(sted, 4), utslag)


print("Ut · bilder/s", fps, "Snorlengde (m)", L)
vis_bilder(d)
plt.figure()
plt.plot(t, x, "o-", label="Ut")
if kontroll:
    k = les(kilde, "C2_kontroll")
    if not np.all(k["fps"] == fps):
        raise ValueError("Bruk samme opptak på vei ut og tilbake.")
    plt.plot(k["bilde"]/k["fps"], k["x_px"]/k["px_per_m"], "x", label="Retur")
    print("Retur")
    vis_bilder(k)
plt.xlabel("Tid i opptaket (s)")
plt.ylabel("Sted langs snora (m)")
plt.legend()


def puls(c, L, merke, bredde):
    """Kort puls mot høyre. Faste ender og Couranttall 1."""
    if c <= 0 or not 0 < bredde < min(merke, L-merke):
        raise ValueError("Sjekk fart, lengde, merke og pulsbredde.")
    sted = np.linspace(0, L, 221)
    dx = sted[1]
    dt = dx/c
    j = np.argmin(abs(sted-merke))
    # To profiler med én rutes forskyvning gir starthastigheten.
    u = np.maximum(0, 1-abs(sted-merke)/bredde)
    forrige = np.maximum(0, 1-abs(sted-merke+dx)/bredde)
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
    tid, signal = puls(c, L, x[-1], 0.08)
    plt.figure()
    plt.plot(t[-1]+tid, signal)
    plt.axhline(0, color="grey", linewidth=0.7)
    plt.title("Modell · utslag ved B over tid")
    plt.xlabel("Tid i opptaket (s)")
    plt.ylabel("Relativt utslag ved siste merke")
if vis_knuter:
    motor = les(kilde, "C2_motor")
    knuter = les(kilde, "C2_knuter")
    print("Knuter (m)", knuter["x_px"]/knuter["px_per_m"])
    print("Veivrunder per motorrunde", motor["veiv_per_motorrunde"][0])
    print("Tid (s), motorvinkel (°) og opptalte veivrunder")
    for rad in zip(motor["tid_s"], motor["motor_grad"], motor["veivrunder_video"]):
        print(*rad)
    plt.figure()
    plt.plot(motor["tid_s"], motor["motor_grad"], "o-")
    plt.xlabel("Tid i vinkelopptaket (s)")
    plt.ylabel("Motorvinkel (grader)")
plt.show()
