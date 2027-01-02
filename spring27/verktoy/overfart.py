"""Ferje · Papirprøver og rutetider. Ingen styring eller søkealgoritme."""
from les import les, med_maalinger, np, plt, vis
from diskret import ferje, kai


def proever(farger, uke10, uke11):
    return dict(farger=farger, proever=[(navn, []) for navn in uke10],
                kontrollproever=[(navn, []) for navn in uke11])


@med_maalinger(proever)
def vis_logg(kilde, kontroll=False, *, farger=None, proever=(), kontrollproever=()):
    if kilde == "sim":
        d = les(kilde, "ferje_kontroll" if kontroll else "ferje")
    else:
        d = ferje(kilde, kontroll, kontrollproever if kontroll else proever, farger)
    print("Forsøk   Tid (s)   Hendelse   Før   Last   Foran   Bak")
    for i, forrige in enumerate(d["tilstand"]):
        if len(forrige) != 4 or not set(forrige) <= {"0", "1"}:
            raise ValueError("Behold alle fire biter, også nuller foran.")
        print(d["forsok"][i], d["tid_s"][i], d["hendelse"][i], forrige,
              d["last"][i], int(d["front"][i]), int(d["bak"][i]))

    return dict(d=d)


def les_kode(kode):
    if len(kode) != 4 or not set(kode) <= {"0", "1"}:
        raise ValueError("Skriv fire biter i anførselstegn.")
    return kode


@med_maalinger(lambda farger, uke10, uke11: dict(farger=farger, tomtur="tomtur"))
def vis_rutetabell(kilde, periode_v, start, *, farger=None, tomtur="", rundturer=6):
    if kilde == "sim":
        d = les(kilde, "ferje_kai")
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
    vis(kilde, "Ferje · tomtur")
    return dict(d=d)
