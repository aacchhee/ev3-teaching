"""B2 · Et utsnitt i hver av to skanninger. Rad før kolonne."""
from les import les, np, plt

kilde = "sim"
kontroll = False
forsok = "ark1"
venstre = 0  # 0 eller 6
steg = 1


def utsnitt(navn):
    d = les(kilde, navn)
    velg = d["forsok"] == forsok
    ark = np.full((11, 11), np.nan)
    ark[d["rad"][velg].astype(int), d["kolonne"][velg].astype(int)] = d["lys_pct"][velg]
    return ark[3:8, venstre:venstre+5].copy()


if steg < 1:
    raise ValueError("Velg minst ett steg.")
rand = utsnitt("B2")
indre = np.s_[1:4, 1:4]
if not np.isnan(rand[indre]).all() or np.isfinite(rand).sum() != 16:
    raise ValueError("Behold bare de 16 randpunktene i utsnittet.")
u = rand.copy()
u[indre] = np.nanmean(rand)
print("Start (%)", u, sep="\n")
for k in range(steg):
    ny = u.copy()
    for j in range(1, 4):
        for i in range(1, 4):
            ny[j, i] = (u[j, i-1] + u[j, i+1] + u[j-1, i] + u[j+1, i])/4
    endring = np.max(abs(ny-u))
    u = ny
print("Største endring i siste steg (prosentpoeng)", endring)
bilder = [("Kjent (%)", rand), ("Anslag (%)", u)]
if kontroll:
    original = rand.copy()
    original[indre] = utsnitt("B2_kontroll")[indre]
    if not np.isfinite(original).all():
        raise ValueError("Ufullstendig kontroll.")
    bilder += [("Original (%)", original), ("Målt − anslag (pp)", original-u)]
fig, akser = plt.subplots(1, len(bilder), figsize=(3.6*len(bilder), 3.5), layout="constrained")
for ax, (navn, bilde) in zip(akser, bilder):
    if "pp" in navn:
        p = ax.imshow(bilde, cmap="coolwarm", vmin=-50, vmax=50)
    else:
        p = ax.imshow(bilde, cmap="gray", vmin=0, vmax=100)
    ax.set_title(navn)
    fig.colorbar(p, ax=ax, shrink=0.6)
plt.show()
