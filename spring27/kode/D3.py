"""D3 · Papirprøver og rutetider. Ingen styring eller søkealgoritme."""
from les import les, np, plt, vis
from diskret import ferje, kai

kilde = "raa"
farger = {}
proever = []           # (fil, liste med hendelser)
kontrollproever = []
tomtur = ""
rundturer = 6  # ved egne manuelle målinger, minst to
uke = 10
kontroll = False    # prøvelogg i uke 11
kode = "1100"       # uke 10 og 12, rekkefølge BUGK
p, q = True, False  # én rad i sannhetstabellen i uke 11
periode_v = 12      # uke 13, ruteminutter
start = 10          # uke 13, første ankomst for ferje 2


def forslag(p, q):
    # Bevisst feil i en tenkt delregel. Bare til sannhetstabellen.
    return p or q


def vis_logg(navn):
    if kilde == "sim":
        d = les(kilde, navn)
    else:
        ny = navn == "D3_kontroll"
        d = ferje(kilde, ny, kontrollproever if ny else proever, farger)
    print("Forsøk   Tid (s)   Hendelse   Før   Last   Foran   Bak")
    for i, forrige in enumerate(d["tilstand"]):
        if len(forrige) != 4 or not set(forrige) <= {"0", "1"}:
            raise ValueError("Behold alle fire biter, også nuller foran.")
        print(d["forsok"][i], d["tid_s"][i], d["hendelse"][i], forrige,
              d["last"][i], int(d["front"][i]), int(d["bak"][i]))


if uke in (10, 12):
    if uke == 10:
        vis_logg("D3")
    if len(kode) != 4 or not set(kode) <= {"0", "1"}:
        raise ValueError("Skriv fire biter i anførselstegn.")
    bonde, ulv, geit, kaal = kode
    print("Kode", kode, "Bonde og ulv på samme side?", bonde == ulv)
    if uke == 12:
        print("Bondens bit etter en tur", 1 - int(bonde))
elif uke == 11:
    print("Papirprøve", p, q, "Forslag", forslag(p, q))
    if kontroll:
        vis_logg("D3_kontroll")
elif uke == 13:
    if kilde == "sim":
        d = les(kilde, "D3_kai")
    else:
        d = kai(kilde, tomtur, farger, rundturer)
    print("Tid (s)   Kai   Hendelse")
    for rad in zip(d["tid_s"], d["kai"], d["hendelse"]):
        print(*rad)
    velg = (d["kai"] == "V") & (d["hendelse"] == "ankomst")
    print("Mellom ankomster til V (s)", np.diff(d["tid_s"][velg]))

    if periode_v <= 0 or start < 0:
        raise ValueError("Bruk positiv periode og start fra minutt 0 eller senere.")
    for rad, forste, periode in [(1, 4, periode_v), (2, start, 18)]:
        for minutt in range(forste, 76, periode):
            plt.barh(rad, 2, left=minutt, height=0.25, color="teal")
            plt.plot(minutt, rad, "ko")
            plt.text(minutt, rad+0.18, str(minutt), ha="center")
    plt.yticks([1, 2], ["Ferje 1", "Ferje 2"])
    plt.ylim(0.5, 2.6)
    plt.xlabel("Ruteminutter")
    plt.title("Planlagt ankomst (prikk) og tid ved kai (stolpe)")
    plt.grid(axis="x")
    plt.tight_layout()
    vis(kilde, "D3 · tomtur")
elif uke == 14:
    print("Bruk grafen fra uke 12. Tegn søketrærne på papir.")
else:
    raise ValueError("Velg uke 10 til 14.")
