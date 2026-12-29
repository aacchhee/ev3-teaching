Prøv én funksjon i nettleseren. Bruk `return` og trykk **Sjekk**. Kodevinduene er uavhengige. Ta funksjonen med til egen fil i VS Code.

### Hvor mange millimeter mangler?

$b,c$ er endringer i hjulvinkel i grader. $d$ er økningen i avstand til veggen i mm. Regn for hånd med $C=176$, $b=c=180$ og $d=81$.

$$E(p,t)=C(b+c)/720-d$$

La `avvik` gi forskjellen mellom hjulvei og målt vei i mm. Hva betyr positivt fortegn?

```{.py-exercise}
#| label: ev3-slip-first
#| caption: Spinner hjulene, eller kommer ekkoet for sent?
#| task: "Fullfør avvik(C, b, c, d). Returner hjulvei minus endring i veggavstand i mm. C er mm per omdreining, b og c er grader. Bruk gjennomsnittet av hjulene."
def avvik(C, b, c, d):
    pass

## TESTS ##
check(avvik(176, 180, 180, 81), 7)
check(avvik(180, 360, 180, 140), -5)
check(avvik(160, 0, 0, 0), 0)
```

### Prøv en rad og en kolonne

Hver rad er ett pådrag. Hver kolonne er ett tidspunkt. Bytt rad i eksemplet. Skriv så ut én kolonne.

```{.pyodide-python}
#| label: ev3-slip-investigate
#| feedback-policy: measurement-study
#| task: "Beregn avvik som funksjon av tid og pådrag. Bruk snitt og partiellderiverte til å velge en kontrollmåling."
tid = [0.2, 0.4, 0.6]
paadrag = [55, 70, 85]
E = [[2, 3, 3], [4, 7, 8], [8, 13, 16]]
rad = 1
for j in range(3):
    print(tid[j], E[rad][j])
```

### Egne turer i VS Code

1. Kjør fem jevnt fordelte pådrag i tilfeldig rekkefølge. Prøv 40–100 % bare med trygg stopplengde. Gjenta tre ganger. Spar siste serie til testen.

::: {.details title="Slik leser dere én tur fra CSV"}

```python
import numpy as np
a = np.genfromtxt("p70_01.csv", delimiter=",", names=True)
i = np.flatnonzero(a["power_pct"] > 0)[0]
t = (a["elapsed_ms"] - a["elapsed_ms"][i]) / 1000
b = a["left_deg"] - a["left_deg"][i]
c = a["right_deg"] - a["right_deg"][i]
d = a["range_mm"] - a["range_mm"][i]
print(np.interp(0.4, t, b))
```

Kontroller kolonnenavn og at første rad med pådrag har startposisjonene. Bruk bare gyldig ekko. Interpoler mellom nabomålinger. `np.interp` gir endeverdier utenfor serien, så sjekk at turen dekker tidene før bremsing.

:::

2. Skriv én funksjon for en rad med avvik og én for stigning mellom to punkter. Bruk gjennomsnittet av to serier ved 0,2, 0,4 og 0,6 s.
3. Tegn to snitt og én nivåkurve. Anslå $E_p$ og $E_t$ med sentraldifferanser i midten. Bruk mm per prosentpoeng og mm/s.
4. Bruk tangentplanet til å forutsi avviket mellom fire målepunkter ved et nytt pådrag. Tegn hva dere venter etter stopp for hver forklaring.

[Gå videre til ny prøve](#slip-research)
