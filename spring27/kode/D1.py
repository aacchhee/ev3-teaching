"""D1 · Papirforsøk. Feilregelen skal aldri styre en motor."""
from les import les

kilde = "sim"
kontroll = False
sperret = {10}
tillatt = {"rod", "bla"}
d = les(kilde, "D1_kontroll" if kontroll else "D1")


def forslag(farge, plass):
    # Bevisst logikkfeil for uke 11. Bare til tabellen.
    r = farge == "rod"
    b = farge == "bla"
    a = plass not in sperret
    return r or (b and a)


for vinkel, plass, farge in zip(d["motor_grad"], d["plass"], d["farge"]):
    print(vinkel, int(plass), farge, "Forslag", forslag(farge, plass))

# Uke 13. Bytt hopp og forutsi neste rest før dere kjører.
hopp = 2
for k in range(4):
    print("Steg", k, "plass", (k*hopp) % 12)

# Uke 14. Sett inn deres egen liste med hopp. Ingen fargeprøve her.
rute = []
plass = 0
for hopp in rute:
    neste = (plass+hopp) % 12
    if hopp not in (2, 5) or neste in sperret:
        print("Sjekk hoppet fra", plass)
        break
    plass = neste
    print("Beregnet stopp", plass)
