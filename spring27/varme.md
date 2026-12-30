# Samme naboregel for to måleserier

[Merker og smuss](merker_og_smuss.md) · [Robotens fart](robotens_fart.md) · [Felles kode](kode/varme.py)

En enkelt måling ligger mye høyere enn begge naboene. Er det en detalj dere vil beholde, eller en forstyrrelse? Prøv først hva som skjer med én topp. Så kan dere undersøke hvor mye av signalet som forsvinner når dere gjentar regnestykket.

## Hvor langt er det til naboen?

I «Merker og smuss» er den vannrette aksen sted i millimeter. I «Robotens fart» er den kjøretid i sekunder. Naboregelen forutsetter at det er like langt, $h$, mellom hvert par av punkter på aksen.

Sjekk rekkefølgen og se etter hull. Funksjonen `jevnt` tegner en rett linje mellom to målinger og leser av verdier med fast mellomrom. Mellom 10 ved 0 s og 16 ved 0,3 s får vi for eksempel 14 ved 0,2 s. Hvilke av de tre tallene har sensoren faktisk målt?

## Hva skjer med toppen etter ett steg?

Kall de tre verdiene fra venstre mot høyre $V$, $M$ og $H$. Vi flytter midtverdien et stykke mot gjennomsnittet av naboene.

$$
M_{\text{ny}}=M+r(V-2M+H).
$$

Med 8, 20 og 12 og $r=0{,}25$ blir den nye verdien $20+0{,}25(8-40+12)=15$. Prøv dette øverst i kodevinduet for uke 5 i Merker og smuss eller Robotens fart. I Jupyter er `glatt` allerede definert, så der trenger dere bare den siste linjen.

```python
from varme import glatt
print(glatt([8, 20, 12], 0.25, 1))
```

Bytt til tre nabomålinger fra deres egen serie. Regn ut midtverdien for hånd og sammenlign med utskriften. De to endeverdiene blir stående.

Se på linjen med `ny[i]` i [funksjonen `glatt`](kode/varme.py). Hvor finner dere de to naboene? Hvorfor henter vi alle tre verdiene fra **forrige** steg, selv når vi allerede har regnet ut en ny verdi til venstre?

## Hvilken klokke er det som går?

I varmeligningen $u_\tau=\kappa u_{xx}$ bruker vi måleserien som startverdier. Her er $x$ aksen dere valgte over. Den kunstige diffusjonstiden $\tau$ teller hvor langt vi er kommet i glattingen. Dere kan la den gå videre lenge etter at bilen har stoppet.

Et Euler-steg på $\Delta\tau$ gir naboregelen med $r=\kappa\Delta\tau/h^2$. Vi bruker enhetsløs diffusjonstid. Da må $\kappa$ ha enhet mm² i «Merker og smuss» og s² i «Robotens fart».

### Når blir regnestykket ustabilt?

Prøv to steg på rekka 0, 4, 0, 4, 0 for hånd. Bruk først $r=1/2$, så $r=0{,}6$. Skriv koeffisienten foran $M$ som $1-2r$. Når blir den negativ? Programmet holder seg til $0\leq r\leq 1/2$.

### Hvor mye betyr størrelsen på tidssteget?

Sett `steg = 8` og `r = 0.25`. Programmet gjør også 16 steg med halvparten så stor $r$ på samme serie. Begge beregningene kommer fram til **samme diffusjonstid**. Les av «Største forskjell med halvert tidssteg». Hvilken enhet har forskjellen, og hvor stor er den sammenlignet med detaljen dere leter etter?

### Hvor lenge vil dere glatte?

Behold $h$, $\kappa$ og $\Delta\tau$. Endre bare `steg`. Med 0 steg ser dere råserien på det jevne gitteret. Øk antall steg og se bort fra ytterkantene når dere sammenligner. Lagre en figur som viser hvilken detalj som forsvinner først.

Les mer i «Gitter», «Eulers metode», «Stabilitet» og «Varmeligningen som filter» i PDE.
