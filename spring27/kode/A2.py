"""A2 · Sveip og lysflate. Alle vinkler er sensorvinkler."""
from les import les, np, plt

kilde = "sim"
kontroll = False
d = les(kilde, "A2")
a, b, lys = d["alfa_grad"], d["beta_grad"], d["lys_pct"]
plt.figure()
for navn in ("sveip1", "sveip2"):
    velg = d["forsok"] == navn
    plt.plot(a[velg], lys[velg], "o-", label=navn)
plt.xlabel("Sving (grader)")
plt.ylabel("Omgivelseslys (%)")
plt.legend()

nett = d["forsok"] == "nett"
alfa, i = np.unique(a[nett], return_inverse=True)
beta, j = np.unique(b[nett], return_inverse=True)
I = np.full((len(beta), len(alfa)), np.nan)
I[j, i] = lys[nett]
if not np.isfinite(I).all() or nett.sum() != I.size:
    raise ValueError("Sjekk at hver retning har én verdi i nettet.")
X, Y = np.meshgrid(alfa, beta)
flate = plt.figure().add_subplot(projection="3d")
flate.plot_surface(X, Y, I, cmap="viridis")
flate.set(xlabel="Sving (°)", ylabel="Vipp (°)", zlabel="Lys (%)")
plt.figure()
plt.clabel(plt.contour(X, Y, I, levels=8))
plt.xlabel("Sving (°)")
plt.ylabel("Vipp (°)")
i, j = 4, 3
print("Punkt (°) og lys (%)", alfa[i], beta[j], I[j, i])
print("Naboer langs svingaksen", I[j, i-1], I[j, i+1])
if kontroll:
    k = les(kilde, "A2_kontroll")
    valg = k["forsok"] == "steg1"
    print("Før og etter (° og %)", k["alfa_grad"][valg], k["beta_grad"][valg], k["lys_pct"][valg])
plt.show()
