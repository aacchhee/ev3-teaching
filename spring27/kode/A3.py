"""A3 · Hver rad beskriver én avsluttet tur."""
from les import les, np, plt

kilde = "sim"
kontroll = False
d = les(kilde, "A3")
p, t = d["paadrag_pct"], d["varighet_s"]
if np.any(d["start_mm"] >= 2550) or np.any(d["slutt_mm"] >= 2550):
    raise ValueError("Kontroller ekkoet før beregning.")
s = d["slutt_mm"] - d["start_mm"]
# I eksemplet teller begge motorene ned når bilen rygger.
hjul = -d["omkrets_mm"]*(d["B_grad"] + d["C_grad"])/720
print("Tur, ultralyd, hjul og målebånd (mm)")
for rad in zip(d["forsok"], s, np.round(hjul, 1), d["baand_mm"]):
    print(*rad)

P, T = np.unique(p), np.unique(t)
S = np.zeros((len(T), len(P)))
for j, tid in enumerate(T):
    for i, verdi in enumerate(P):
        utvalg = (t == tid) & (p == verdi)
        if not utvalg.any():
            raise ValueError("Mangler en kombinasjon.")
        S[j, i] = np.mean(s[utvalg])
X, Y = np.meshgrid(P, T)
flate = plt.figure().add_subplot(projection="3d")
flate.plot_surface(X, Y, S, cmap="viridis")
flate.set(xlabel="Pådrag (%)", ylabel="Varighet (s)", zlabel="Lengde (mm)")
plt.figure()
plt.plot(P, S[1, :], "o-")
plt.xlabel("Pådrag (%)")
plt.ylabel("Lengde (mm)")
plt.title(f"Varighet {T[1]} s")
if kontroll:
    k = les(kilde, "A3_kontroll")
    print("Nye turer (mm)", k["slutt_mm"] - k["start_mm"], k["baand_mm"])
plt.show()
