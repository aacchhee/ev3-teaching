Prøv én funksjon i nettleseren. Bruk `return` og trykk **Sjekk**. Kodevinduene er uavhengige. Ta funksjonen med til egen fil i VS Code.

### Ett sekund for hånd

La $u=T-20$. Endene holdes på null. Papirets 3 cm svarer til $h=1$ cm på en 8 cm lang list.

$$u_t=\kappa u_{xx}, \qquad r=\kappa\Delta t/h^2$$

Bruk $\kappa=0{,}25$ cm²/s og $\Delta t=1$ s. Regn ett steg på `[0,0,80,0,0]`. Alle punkter skal lese fra den gamle raden. Returner `m + r*(v-2*m+h)` der `h` i koden er høyre nabo.

```{.py-exercise}
#| label: ev3-heat-first
#| caption: Når kan roboten frigjøre delen?
#| task: "Fullfør steg(v, m, h, r) for én temperatur. v, m og h er venstre, midtre og høyre temperatur, r er diffusjonstallet. Bruk m+r*(v-2*m+h)."
def steg(v, m, h, r):
    pass

## TESTS ##
check(steg(0, 80, 0, 0.25), 40)
check(steg(20, 20, 20, 0.4), 20)
check(steg(0, 0, 80, 0.25), 20)
```

### Flytt flekken

Ville en måler i midten gitt grønt allerede ved start?

```{.pyodide-python}
#| label: ev3-heat-investigate
#| feedback-policy: pde-investigation
#| task: "Utled et eksplisitt varmesteg. Bygg en tidsstyrt port og avgjør hvor tidlig hele delen kan frigis."
u = [0, 0, 80, 0, 0, 0, 0, 0, 0]
print("Midten", 20+u[4], "varmest", 20+max(u))
```

### Sju ventetider i VS Code

1. Skriv `neste_rad(u,r)` med en kopi og en løkke over indre punkter.
2. Sjekk ved 0, 5, 10, …, 120 s. Returner første tidspunkt da **alle** verdiene er under 10, eller meld at tiden ikke holder. Gjenta for hver startposisjon.
3. Sammenlign med å sjekke bare midten. Hva skjer med vektene ved $r=0{,}6$?

**Matematisk kontroll.** Verifiser løsningen nedenfor ved derivasjon. Bruk dens startprofil. Sammenlign største feil ved 20 s for $(h,\Delta t)=(1,1)$ og $(0{,}5,0{,}25)$.

$$u=e^{-\kappa(\pi/8)^2t}\sin(\pi x/8)$$

**Starthjelp.** Bruk [ukesoppgaven i PDE 4.5](pde-04-rod.qmd#weekly-problem) som utgangspunkt.

[Gå videre til ny prøve](#heat-research)
