Prøv én funksjon i nettleseren. Bruk `return` og trykk **Sjekk**. Kodevinduene er uavhengige. Ta funksjonen med til egen fil i VS Code.

### En puls på papir

Vis at $u(x,t)=f(x-ct)$ løser $u_t+cu_x=0$ for glatt $f$. En trekant med topp 1 ved 0 cm faller til null ved ±10 cm. Når ser en måler ved 20 cm mer enn 0,7 ved 10 cm/s?

Bruk oppvindsmetoden. Velg venstre nabo for positiv fart, høyre for negativ. Naboen får vekt `abs(c)*dt/dx` og midten resten.

```{.py-exercise}
#| label: ev3-belt-first
#| caption: Skal vi stanse transportbåndet?
#| task: "Fullfør flytt(v, m, h, c, dt, dx) med oppvindsmetoden. Bruk venstre nabo v ved positiv c og høyre h ved negativ c. Vekten til naboen er abs(c)*dt/dx og resten ligger på m."
def flytt(v, m, h, c, dt, dx):
    pass

## TESTS ##
check(flytt(1, 0, 0, 10, 0.1, 2), 0.5)
check(flytt(1, 0, 0, -10, 0.1, 2), 0)
check(flytt(0, 1, 0, 0, 1, 1), 1)
```

### Regneeksempel i nettleseren

Flytt toppen én rute. Forutsi målerens nye startverdi.

```{.pyodide-python}
#| label: ev3-belt-investigate
#| feedback-policy: pde-investigation
#| task: "Bruk en optisk puls til å skille ujevn bevegelse, tidsprøving og numerisk utjevning i adveksjon."
x = list(range(-20, 41, 2))
u = [max(0, 1-abs(p)/10) for p in x]
print("Topp", max(u), "ved måleren", u[x.index(20)])
```

### Kan programmet viske ut toppen?

I VS Code lager dere en ny rad fra den gamle. Bruk null ved innløp, fri utstrømning og $|c|\Delta t/\Delta x\le1$. Bruk 10 cm/s bare i regneeksemplet.

- Prøv $(\Delta x,\Delta t)$ lik (2 cm, 0,2 s), (2 cm, 0,1 s) og (1 cm, 0,05 s).
- Sammenlign verdien etter 2 s, høyeste verdi og om alarmen gikk.

**Starthjelp.** Bruk [ukesoppgaven i PDE 5.5](pde-05-flow.qmd#weekly-problem) som utgangspunkt.

### Finn merkene i en logg

Kjør eksemplet. Hvilke tall ville lurt en alarm som lette på hele stripen?

```{.pyodide-python}
#| label: ev3-belt-markers
#| feedback-policy: pde-investigation
#| task: Skill de to svarte referansemerkene fra pulsen. Finn et tilfelle som skal avvises.
t = [i*0.05 for i in range(17)]
lys = [80,10,10,10,80,80,70,46,24,46,70,80,80,10,10,10,80]
u = [(80-r)/70 for r in lys]
grupper = []
for i in range(len(u)):
    if u[i] > 0.95:
        if i == 0 or u[i-1] <= 0.95:
            grupper.append([])
        grupper[-1].append(i)
print("Indekser per merke", grupper)
```

::: {.details title="Les EV3-filen i VS Code"}

```python
import numpy as np
a = np.genfromtxt("stripe.csv", delimiter=",", names=True)
t = a["elapsed_ms"] / 1000
lys = a["light"]
```

Erstatt 80 og 10 i eksemplet med egne målinger. Kontroller stigende tid. Finn to atskilte grupper over 0,95 med minst tre målinger hver og hvitt før, mellom og etter. Gjenta turen ved tvil.

:::

1. Finn gjennomsnittstidene $t_1,t_2$ i de to gruppene. Beregn middelhastigheten. Sammenlign jevne turer ved samme papirposisjon $z=24(t-t_1)/(t_2-t_1)$ cm.
2. Bruk bare 2–22 cm. Fjern også svarte grupper og overgangene til hvitt etter indeks. Ved rykk kan de havne inne i vinduet.
3. Finn første passering over 0,7 eller meld at den mangler. Prøv med annenhver måling fra samme fil. Hold modellen fast.

[Gå videre til ny prøve](#belt-research)
