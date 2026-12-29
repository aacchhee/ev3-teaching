"""B1b · Sammenlign endringene mellom de samme tidspunktene."""
from les import les, np, plt
from varme import jevnt, glatt, sammenlign

kilde = "sim"
kontroll = False
steg = 3
r = 0.25
h = 0.05  # sekunder
fra_s = 2.9     # start på et utsnitt av turen
til_s = 3.2     # slutt på utsnittet

d = les(kilde, "B1b_kontroll" if kontroll else "B1b")
if np.any(d["avstand_mm"] >= 2550):
    raise ValueError("Kontroller ekkoet.")
# Begge tellere avtar i eksemplet. Vinklene er endringer fra start.
hjul = -d["omkrets_mm"]*(d["B_grad"] + d["C_grad"])/720
t, s = jevnt(d["tid_s"], d["avstand_mm"], h)
_, sh = jevnt(d["tid_s"], hjul, h)
u = glatt(s, r, steg)
midt = (t[1:] + t[:-1])/2
v = np.diff(u)/h
vh = np.diff(sh)/h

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

fig, (pos, fart) = plt.subplots(2, 1, sharex=True, figsize=(8, 7), constrained_layout=True)
pos.plot(t, s, ".-", label="Avstand til veggen")
pos.plot(t, u, label="Etter glatting")
pos.set_ylabel("Avstand (mm)")
pos.set_title(f"{'Kontrolltur' if kontroll else 'Første tur'} · {steg} steg")
pos.legend()
fart.plot(midt, np.diff(s)/h, ".", label="Rå avstand")
fart.plot(midt, v, label="Glattet avstand")
fart.plot(midt, vh, label="Hjul")
for akse in (pos, fart):
    if utsnitt.any():
        akse.axvspan(fra_s, til_s, color="grey", alpha=0.15)
fart.set_xlabel("Tid (s)")
fart.set_ylabel("Fart bort fra veggen (mm/s)")
fart.legend()
plt.show()
