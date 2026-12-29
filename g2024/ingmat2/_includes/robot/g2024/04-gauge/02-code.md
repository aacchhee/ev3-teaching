Prøv én funksjon i nettleseren. Bruk `return` og trykk **Sjekk**. Kodevinduene er uavhengige. Ta funksjonen med til egen fil i VS Code.

### Hvilken millimeter betyr mest?

Bruk $V(d,h)=\pi d^2h/4$. Finn begge partiellderiverte med enheter. Ved $d=10$ og $h=12$ cm, hva gir størst utslag, 1 mm ekstra diameter eller høyde?

Bruk `math.pi` og returner volum i cm³.

```{.py-exercise}
#| label: ev3-gauge-first
#| caption: Kan vi godkjenne sylinderen?
#| task: "Fullfør volum(d, h) for en sylinder når diameter og høyde er oppgitt i cm. Bruk math.pi og returner cm³."
def volum(d, h):
    import math
    pass

## TESTS ##
check(volum(2, 1), 3.141592653589793, tol=1e-6)
check(volum(4, 3), 37.69911184307752, tol=1e-6)
check(volum(0, 4), 0)
```

### Fire prøvebokser

Forutsi hvilke endepunkter som gir minst volum. Sjekk særlig boks fire.

```{.pyodide-python}
#| label: ev3-gauge-investigate
#| feedback-policy: measurement-study
#| task: "Undersøk hvordan to målefeil forplanter seg i en volumkontroll. Test et Tayloranslag med en restgrense."
maal = [(10.0, 12.0), (9.8, 12.0), (9.4, 12.0), (10.0, 11.9)]
a, b = 0.1, 0.2
for d, h in maal:
    print("Mulig diameter", d-a, d+a, "mulig høyde", h-b, h+b)
```

### Egen måler i VS Code

1. Skriv en funksjon for lineært Tayloranslag når målene endres med $u,v$. Utvid $V(d+u,h+v)$ og finn det eksakte restleddet.
2. Begrens resten når $|u|\le a$ og $|v|\le b$. Kontroller at alle mulige mål er positive.
3. Bruk lineær del og restgrense til å finne et volumintervall. Godkjenn hvis hele intervallet er minst 900. Avvis hvis alt er under. Ellers må dere måle igjen.
4. Sammenlign med eksakt minimum og maksimum i hjørnene. Får boks fire samme svar?

[Gå videre til ny prøve](#gauge-research)
