Prøv én funksjon i nettleseren. Bruk `return` og trykk **Sjekk**. Kodevinduene er uavhengige. Ta funksjonen med til egen fil i VS Code.

### Prøv begge valg for hånd

$K$ betyr start. En pil er usann bare når venstresiden er sann og høyresiden usann. Hvilke regler bryter dere ved start og ved stopp i situasjonen fra pulten?

| Regler | Krav |
|:--|:--|
| Sikkerhet | 1. $F\Rightarrow\neg K$ og 2. $P\Rightarrow\neg K$ |
| Sikkerhet | 3. $K\Rightarrow B$ og 7. $K\Rightarrow\neg F$ |
| Oppdrag | 4. $(S\land\neg P)\Rightarrow K$ |
| Oppdrag | 5. $(B\land\neg F)\Rightarrow K$ |
| Gyldig inngang | 6. $D\Rightarrow P$ |

Fullfør `impliserer`. Husk usant premiss.

```{.py-exercise}
#| label: ev3-vacuum-first
#| caption: Hvilken regel må verkstedet endre?
#| task: "Fullfør impliserer(a, b) for boolske verdier. Returner sannhetsverdien til hvis a så b. Husk også tilfellet med usant premiss."
def impliserer(a, b):
    pass

## TESTS ##
check(impliserer(True, False), False)
check(impliserer(False, False), True)
check(impliserer(False, True), True)
check(impliserer(True, True), True)
```

### Finn en ugyldig rad

Rekkefølgen er `B,F,P,D,S`. Hva endres hvis dere snur ett bit?

```{.pyodide-python}
#| label: ev3-vacuum-investigate
#| feedback-policy: python-debugging
#| task: "Prøv en robotkontroller med sannhetstabell, logisk ekvivalens, disjunktiv normalform og moteksempel."
from itertools import product
rader = list(product([False, True], repeat=5))
print(len(rader), rader[:4])
```

### Reparer reglene i VS Code

1. Returner numrene på brutte regler for én rad og ett valg av $K$. Skill ut brudd på 6. Tell gyldige rader med null, ett og to lovlige valg.
2. Hvilke to regler sier det samme? Prøv uten 1, uten 7 og uten begge.
3. Gjeninnfør all sikkerhet. Endre bare 4 og 5. Dere kan bruke $K$ som premiss. Maskinen skal starte akkurat når den har strøm, beholderen har plass, rommet er tomt og gulvet er skittent.
4. Skriv ett OG-ledd med alle fem variabler per gyldig startrad. Kombiner med ELLER til disjunktiv normalform og forenkle ved hjelp av 6.

[Gå videre til ny prøve](#vacuum-research)
