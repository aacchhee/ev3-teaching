Prøv én funksjon i nettleseren. Bruk `return` og trykk **Sjekk**. Kodevinduene er uavhengige. Ta funksjonen med til egen fil i VS Code.

### Hvem er naboer?

List naboene til 5 og 6. Steng 5 på grunnkartet. Hvor mange kan dere nå fra 0? Tegn de to første nivåene i et bredde-først-tre på åpent kart.

Returner sorterte naboer i begge retninger. Stengt punkt har ingen naboer. `-1` betyr åpent kart.

```{.py-exercise}
#| label: ev3-routes-first
#| caption: Når er korteste vei raskest?
#| task: "Fullfør naboer(v, kanter, stengt). Hver kant er et par heltall og går begge veier. Returner en sortert liste over naboene som fortsatt kan nås direkte. Et stengt punkt har ingen naboer. -1 betyr ingen sperring."
def naboer(v, kanter, stengt):
    svar = []
    for a, b in kanter:
        # Vurder begge retningene og hopp over stengt punkt.
        pass
    return sorted(svar)

## TESTS ##
check(naboer(1, [(1, 3), (0, 1)], -1), [0, 3])
check(naboer(1, [(1, 3), (0, 1)], 3), [0])
check(naboer(1, [(1, 3)], 1), [])
```

### Finn broen

Først kommer vannrette kanter, så loddrette. Hva skjer hvis 6 forsvinner?

```{.pyodide-python}
#| label: ev3-routes-investigate
#| feedback-policy: python-debugging
#| task: "Bygg en graf og to søketrær. Velg et tiltak mot blokkering og kontroller reisekostnaden med roboten."
kanter = [(0,1),(2,3),(4,5),(5,6),(6,7),(8,9),(10,11)]
for i in range(8):
    kanter.append((i, i+4))
print(len(kanter), "kanter")
```

### Tegn og programmer i VS Code

1. Skriv bredde-først-søk (BFS) med en liste som kø. Merk ved første besøk. Lagre forelderen og legg naboen bakerst.

::: {.details title="Starthjelp til køen og en ferdig funksjon for å hente stien"}

~~~python
ko = [0]
forelder = [-1]*12
forelder[0] = 0
les = 0
while les < len(ko):
    v = ko[les]
    les += 1
    for w in naboer(v, kanter, -1):
        pass
~~~

Bytt `pass` med en test på om `forelder[w]` fortsatt er `-1`. Etter 0 skal 1 og 4 stå i kø. Bytt ut `-1` i kallet til `naboer` ved sperring.

```python
def rute(forelder, maal):
    if forelder[maal] == -1:
        return []
    sti = [maal]
    while sti[-1] != 0:
        sti.append(forelder[sti[-1]])
    return sti[::-1]
```

Bruk `rute` når start har seg selv som forelder, alle andre foreldre er besøkt tidligere og uoppdagede punkter har `-1`.

:::

2. Tegn et dybde-først-tre (DFS) for hånd. Besøk laveste ledige nabo først i begge søk. Skill besøksrekkefølge fra ruten.
3. Test grunnkart og begge utvidelser med én sperring om gangen fra 1 til 10. Start nytt søk i hvert ubesøkt område. Tell største komponent og om 11 kan nås fra 0. Sammenlign snitt og verstefall.
4. Finn to like korte stier med forskjellig antall svinger. Forutsi kjøretidene med egne målinger.

[Gå videre til ny prøve](#routes-research)
