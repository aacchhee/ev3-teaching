Prøv én funksjon i nettleseren. Bruk `return` og trykk **Sjekk**. Kodevinduene er uavhengige. Ta funksjonen med til egen fil i VS Code.

### Hva koster én tur?

En rød og en blå ordre ligger på samme linje. Hvorfor er midten best når hver tur koster avstanden i andre potens?

Returner kvadrert avstand fra `(x,y)` til `(a,b)` i cm².

```{.py-exercise}
#| label: ev3-depot-first
#| caption: Hvor skal vi sette laderen?
#| task: "Fullfør kost(x, y, a, b). Returner kvadrert avstand fra (x,y) til (a,b) i cm²."
def kost(x, y, a, b):
    pass

## TESTS ##
check(kost(0, 0, 3, 4), 25)
check(kost(1, 2, 1, 2), 0)
check(kost(2, 1, 5, 1), 9)
```

### Prøv et skift

Bytt to blå ordre til gule. Hvor tror dere laderen bør flyttes?

```{.pyodide-python}
#| label: ev3-depot-investigate
#| feedback-policy: measurement-study
#| task: "Velg ladeplass med en vektet kostnadsflate. Klassifiser et kritisk punkt og kontroller hele randen."
stasjoner = [(0, 0), (100, 0), (0, 100)]
antall = [3, 15, 2]
for i in range(3):
    print(stasjoner[i], antall[i])
```

### Egne ordre i VS Code

La $n_i$ være antall ordre ved stasjon $i$. Bedriften gir lange turer ekstra vekt.

$$F(x,y)=\sum_i n_i[(x-x_i)^2+(y-y_i)^2]$$

1. Skriv en funksjon for $F$. Søk over alle hele cm på platen med to løkker. Lagre laveste verdi og punktet som ga den.
2. Finn det frie kritiske punktet fra gradienten. Klassifiser det med andrederiverttesten. Undersøk også alle fire kanter og endepunktene. Stemmer minimum med søket? Tegn et snitt.
3. Finn så punktet som gir kortest mulig **lengste tur** på samme rutenett. Ta med alle tre stasjoner, også de uten ordre.

[Gå videre til ny prøve](#depot-research)
