Prøv én funksjon i nettleseren. Bruk `return` og trykk **Sjekk**. Kodevinduene er uavhengige. Ta funksjonen med til egen fil i VS Code.

### Ett punkt for hånd

Med $-\Delta u=f$ og $h=1$ gir hvert indre punkt én ligning. $V,H,O,N$ er venstre, høyre, øvre og nedre nabo.

$$4u-V-H-O-N=h^2 f$$

Regn med fire naboer på 20 og en kilde på 40. Returner punktverdien når `last` er $h^2f$.

```{.py-exercise}
#| label: ev3-plate-first
#| caption: Hvor bør vi åpne inspeksjonsluken?
#| task: "Fullfør sentrum(v, h, o, n, last). De fire første tallene er naboene. last er h² ganger kildestyrken. Returner den ukjente punktverdien."
def sentrum(v, h, o, n, last):
    pass

## TESTS ##
check(sentrum(20, 20, 20, 20, 40), 30)
check(sentrum(1, 2, 3, 4, 0), 2.5)
check(sentrum(0, 0, 0, 4, -4), 0)
```

### To punkter i Python

To punkter deler én kant og har tre kjente naboer hver. Hvilket blir varmest? Bytt plass på kilden.

```{.pyodide-python}
#| label: ev3-plate-investigate
#| feedback-policy: pde-investigation
#| task: "Bygg en modell av en plate med Laplaces og Poissons ligning. Velg ett målepunkt som kan skille to mulige kilder."
import numpy as np
A = np.array([[4., -1.], [-1., 4.]])
b = np.array([60.+80, 60.])
u = np.linalg.solve(A, b)
print(u, A @ u - b)
```

### Ni punkter i VS Code

1. Nummerer de ni indre punktene radvis fra 0. Bygg en 9 × 9 matrise og en høyreside med én løkke. Legg hver kjent nabo til høyresiden. Sjekk et konstant felt uten kilde.
2. Sett $f=80$ i punkt $(2,1)$ og null ellers. Løs systemet. Flytt kilden til $(2,3)$ og gjenta. Kontroller ett punkt med `sentrum`.
3. Ranger lukene etter forskjellen mellom feltene. Gjenta etter omregning til nærmeste kort. Rund først til seks desimaler. Ved lik avstand velger dere det høyeste kortet.

**Matematisk kontroll.** Verifiser ved derivasjon at $x+y$ løser Laplace og $2-x^2-y^2$ løser Poisson med $f=4$ og tilhørende randverdier.

**Starthjelp.** Bruk [ukesoppgaven i PDE 3.5](pde-03-plate.qmd#weekly-problem) som utgangspunkt.

[Gå videre til ny prøve](#plate-research)
