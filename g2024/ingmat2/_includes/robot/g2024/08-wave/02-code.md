Prøv én funksjon i nettleseren. Bruk `return` og trykk **Sjekk**. Kodevinduene er uavhengige. Ta funksjonen med til egen fil i VS Code.

### Hvor er strengen stille?

Bruk faste ender, $L=0{,}8$ m og $c=0{,}4$ m/s. Verifiser ved derivasjon at formen under løser $u_{tt}=c^2u_{xx}$ og har startfart null.

$$u=\sin(k\pi x/L)\cos(k\pi ct/L)$$

Sett `r = c*dt/dx`. Første steg er `m + dt*fart + r*r*(v-2*m+h)/2`. Regn for hånd med midten 1 cm, naboer og startfart null og `r=1`.

```{.py-exercise}
#| label: ev3-wave-first
#| caption: Hvor skal vibrasjonsvakten stå?
#| task: "Fullfør start(v, m, h, r, dt, fart) for det første tidssteget. Bruk m + dt*fart + r*r*(v-2*m+h)/2. r er c*dt/dx, og fart er starthastigheten i dette punktet."
def start(v, m, h, r, dt, fart):
    pass

## TESTS ##
check(start(0, 1, 0, 1, 0.1, 0), 0)
check(start(0, 0, 0, 1, 0.1, 2), 0.2)
check(start(1, 1, 1, 0.5, 0.2, 0), 1)
```

### Tegn formene for k = 1, 2 og 3

Gjett hva merke 4 ser. Hvorfor kan et nesten-null få feil fortegn?

```{.pyodide-python}
#| label: ev3-wave-investigate
#| feedback-policy: pde-investigation
#| task: "Test bølgeligningen med startform og starthastighet. Finn en plassering som oppdager flere svingemønstre."
from math import sin, pi
for k in [1, 2, 3]:
    rad = [sin(k*pi*i/8) for i in range(9)]
    print(k, round(rad[4], 5))
```

### Sammenlign måleplasser i VS Code

1. Bruk tre separate tidsrader. Neste verdi er $2m-f+r^2(v-2m+h)$ der $f$ er forrige utslag i punktet. Hold endene på null.
2. Kjør 4 s med $r=1$ og $0{,}5$. Sammenlign første form med eksakt løsning ved 1,5 s.
3. Del største absolutte utslag ved hvert merke på det største på hele snora i samme tidsrom. Når er brøken udefinert?
4. Velg merket med høyest minsteandel over de tre formene. Velg deretter et par der beste merke teller for hver form.

**Starthjelp.** Bruk [ukesoppgaven i PDE 6.5](pde-06-string.qmd#weekly-problem) som utgangspunkt.

[Gå videre til ny prøve](#wave-research)
