"""D3 · Tabeller og rutetider. Ingen styring eller søkealgoritme."""
from les import les, np, plt

kilde = "sim"
kontroll = False
d = les(kilde, "D3_kontroll" if kontroll else "D3")
for i, kode in enumerate(d["tilstand"]):
    if len(kode) != 4 or not set(kode) <= {"0", "1"}:
        raise ValueError("Behold alle fire biter, også nuller foran.")
    print(d["forsok"][i], d["hendelse"][i], kode, d["last"][i],
          "Brytere foran og bak", d["front"][i], d["bak"][i])


# Uke 10. Bytt rad og undersøk én brikke om gangen.
kode = d["tilstand"][0]
bonde, ulv, geit, kaal = kode
print("Bonde og ulv på samme side?", bonde == ulv)


def forslag(p, q):
    # Bevisst feil i en tenkt delregel. Bare til sannhetstabellen.
    return p or q


p, q = True, False
print("Forslag til avgang", forslag(p, q))

# Uke 13. En egen prøverute uten passasjerer.
vis_kai = False
if vis_kai:
    d = les(kilde, "D3_kai")
    velg = (d["kai"] == "V") & (d["hendelse"] == "ankomst")
    print("Mellom ankomster til V (s)", np.diff(d["tid_s"][velg]))
    start = 10
    slutt = 75
    for rad, forste, periode in [(1, 4, 12), (2, start, 18)]:
        for minutt in range(forste, slutt, periode):
            plt.plot(minutt, rad, "ko")
            plt.plot([minutt, minutt+2], [rad, rad], linewidth=6, color="teal")
    plt.yticks([1, 2], ["Ferje 1", "Ferje 2"])
    plt.xlabel("Ruteminutter")
    plt.grid(axis="x")
    plt.show()
