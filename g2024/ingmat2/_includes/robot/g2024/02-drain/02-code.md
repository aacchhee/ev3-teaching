Prøv én funksjon i nettleseren. Bruk `return` og trykk **Sjekk**. Kodevinduene er uavhengige. Ta funksjonen med til egen fil i VS Code.

### Én rute for hånd

Hjørnene ligger på 1000, 1012, 1012 og 1012 mm. Vannet står på 1008 mm.

- **A** Finn de fire dybdene. Ta gjennomsnittet.
- **B** Ta gjennomsnittet av høydene. Finn dybden deretter.

Blir det like mange liter? Fullfør `dybde` med `return`. Et tørt punkt har dybde null.

```{.py-exercise}
#| label: ev3-drain-first
#| caption: Holder én tank på sykkelveien?
#| task: "Fullfør dybde(h, v). Returner vanndybden i mm ved høyde h og vannstand v. Tørre merker har dybde null."
def dybde(h, v):
    pass

## TESTS ##
check(dybde(1000, 1008), 8)
check(dybde(1012, 1008), 0)
check(dybde(4, 4), 0)
```

### Prøv på tallene fra fellesmodulen

Dette er et eget regneeksempel. Finn de våte punktene. Hev vannstanden 1 mm.

```{.pyodide-python}
#| label: ev3-drain-investigate
#| feedback-policy: measurement-study
#| task: "Anslå vannvolum fra en målt flate og velg fire nye punkter der en feil kan endre bestillingen."
h = [[1016, 1004, 1000, 1007, 1024],
     [1020, 1012, 1005, 1009, 1025],
     [1026, 1018, 1011, 1016, 1030]]
for rad in h:
    print(min(rad), max(rad))
```

### Eget kart i VS Code

1. Skriv `rute(a,b,c,d,v)` som gir både A og B i liter. Sjekk mot håndregningen.
2. Bruk to løkker over to rader og fire kolonner. Legg én rute om gangen til hver sum. Prøv eksempeltallene før egne høyder.
3. Skisser dammen. Anslå begge partiellderiverte ved et indre punkt med 1 m mellom merkene. Stemmer retningen for bratteste fall med skissen?

[Gå videre til ny prøve](#drain-research)
