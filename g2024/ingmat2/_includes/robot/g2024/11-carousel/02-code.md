Prøv én funksjon i nettleseren. Bruk `return` og trykk **Sjekk**. Kodevinduene er uavhengige. Ta funksjonen med til egen fil i VS Code.

### Hvor havner pekeren?

Et hopp på $k$ fra plass $i$ ender i $(i+k)\bmod n$. Prøv fra 11 med et hopp fram og fra 0 med et hopp bakover. Bruk `%` i funksjonen.

```{.py-exercise}
#| label: ev3-carousel-first
#| caption: Hvilke pakker blir aldri hentet?
#| task: "Fullfør neste(i, k, n) for et positivt antall plasser n. Returner neste plass med % slik at svaret er mellom 0 og n-1, også for negative k."
def neste(i, k, n):
    pass

## TESTS ##
check(neste(10, 5, 12), 3)
check(neste(1, -4, 12), 9)
check(neste(0, 12, 12), 0)
```

### Finn en vei fra 0 til 1

Hopp på fire og seks koster ett poeng. Fem koster to. Gjett hvor eksemplet ender før dere kjører.

```{.pyodide-python}
#| label: ev3-carousel-investigate
#| feedback-policy: python-debugging
#| task: "Bruk modulær aritmetikk, Euklids algoritme og et bevis til å velge trinn i en karusell."
plass = 0
for hopp in [4, 5, 4]:
    plass = (plass + hopp) % 12
    print(plass)
```

### Sammenlign styringer i VS Code

1. Skriv Euklids algoritme. Erstatt $(a,b)$ med $(b,a\bmod b)$ til $b=0$.
2. Tell hvor mange plasser ett fast hopp besøker før gjentakelse for $n=8,\ldots,24$. Sammenlign med $n/\gcd(n,k)$. Bevis formelen fra kravet $n\mid mk$ for retur etter $m$ hopp.
3. Start med mengden `{0}`. Legg til alle etterfølgere med de to tillatte hoppene til mengden slutter å vokse. Sammenlign tilbudene.
4. Prøv en billig styring som veksler fast, først fire, så fem. Når har både plass og neste hopp gjentatt seg?

[Gå videre til ny prøve](#carousel-research)
