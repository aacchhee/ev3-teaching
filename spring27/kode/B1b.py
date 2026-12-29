"""B1b · Sammenlign endringene mellom de samme tidspunktene."""
from les import les, np, plt
from varme import jevnt, glatt

kilde = "sim"
kontroll = False
r, steg = 0.25, 3
h = 0.05  # sekunder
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
print("Første intervall (s), fart (mm/s)", t[:2], v[0], vh[0])
plt.plot(midt, np.diff(s)/h, ".", label="Rå avstand")
plt.plot(midt, v, label="Glattet avstand")
plt.plot(midt, vh, label="Hjul")
plt.xlabel("Tid (s)")
plt.ylabel("Fart bort fra veggen (mm/s)")
plt.legend()
plt.show()
