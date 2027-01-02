# Sorteringskarusell

**Hvor få hopp trenger karusellen for å komme fra plass 0 til plass 3 hvis den ikke får stoppe på plass 10?**

En rund skive har tolv plasser med fargede brikker, nummerert fra 0 til 11. En motor dreier skiva, og en fast sensor leser fargen på brikken foran seg. Først skal dere lage en regel for hvilke brikker som skal godkjennes. Så skal dere finne den korteste ruta når skiva bare kan hoppe 2 eller 5 plasser fram om gangen, og én plass er stengt.

::: {.nett}
[Velg prosjekt](valg.md) · [Karusellen og fargene](utstyr/dreiefot.md) · [Skive](ark/sorteringskarusell.pdf)
:::

![Karusell med tolv felt og en fast fargesensor over kanten](bilder/skive.png)
*En fast sensor leser fargen på feltet under seg. Pekeren viser hvilken av de tolv plassene som er ved sensoren.*

## Før dere begynner

**Målingen.** Sensoren gir en fargekode, og motoren teller hvor mange grader den har dreid. I eksempeldataene er 90 motorgrader én plass. Har motoren dreid 450°, står skiva på plass 5. Etter plass 11 kommer plass 0 igjen, så 1080° er tilbake ved plass 0.

**Matematikken.** Skiva står på en av tolv plasser, og det finnes ikke noe mellom dem. En brikke er godkjent eller ikke. Slike problemer hører til **diskret matematikk**. I stedet for å derivere teller vi, sorterer og undersøker tilfeller.

Plassen etter et hopp finner vi med rest. Fem plasser fram fra plass 9 gir 14, og resten når vi deler på 12, er 2. Tegn en prikk for hver plass og en pil for hvert lovlige hopp. Da har dere en **graf**, og spørsmålet øverst handler om å finne den korteste veien i den.

| Uke | Spørsmål | Matematikk |
| ---- | ----------- | ------------ |
| 10 | Hvilke observasjoner består begge kontrollene? | Mengder og snitt |
| 11 | Kan én rad avsløre en feil i regelen? | Sannhetstabell og moteksempel |
| 12 | Finnes det et hopp som alltid virker? | Kvantorer og grafer |
| 13 | Hvor mange hopp tar en runde? | Rest og største felles divisor |
| 14 | Hva er den korteste veien til plass 3? | Bredde-først-søk |

## Kom i gang

::: {.nett}
Alt skjer her på siden. Klikk i et kodevindu og trykk **Shift + Enter**. Eksempelmålinger ligger klare, så dere kan gå rett til uka dere jobber med.

Vil dere heller jobbe på egen maskin? [Last ned hele prosjektet](pakker/sorteringskarusell.zip). Der ligger de samme oppgavene som Jupyter-notatbok og som vanlige Python-filer.
:::
::: {.maskin}
Klikk i en kodecelle og trykk **Shift + Enter**. Eksempelmålinger følger med, så dere kan gå rett til uka dere jobber med.
:::

### Egne målinger {#opptak}

Vent med dette til karusellen er klar.

1. **Bygg** [karusellen](https://aacchhee.github.io/brickstudio/?view=guides&robot=sorting-carousel&lang=nb) og gjør [sjekkene før første runde](utstyr/dreiefot.md). Skriv ut [skiva](ark/sorteringskarusell.pdf) i 100 %.
2. **Finn fargekodene.** Les av fargekoden for hver brikke og for en tom plass i [Port View](data.md#port-view) på EV3. Alle tomme plasser skal gi samme kode, 6 eller 7. Skriv den koden i `tom` i robotprogrammet.
3. **Ta opp en hel runde.** Åpne [robotprogrammet](robot/sorteringskarusell.py) i Brick Studio og la `forsok = 1` stå. Sjekk at `tom` og `fortegn` fortsatt stemmer etter at dere åpnet programmet. Still pekeren på 0 fra 11 før hver runde. Velg **Registrer data** og så **Kjør kode og registrer**. Ved oransje lys trykker dere på midtknappen innen 12 s fra start og slipper innen 14 s. Se etter at pekeren viser 0, 1, 2 og så videre til 11 og tilbake til 0. Stans hvis skiva forskyver seg. Kall opptaket `runde1` og velg [**Send til prosjektet**]{.nett}[**Lagre CSV**. Legg fila i mappa `opptak`]{.maskin}. I uke 11 tar dere en ny runde og kaller den `runde2`.
4. **Skriv inn kodene.** Legg fargekodene i `farger`. Gir rødt kode 5 og tom plass kode 6, skriver dere `{5: "rod", 6: "tom"}`. De andre navnene er `bla`, `gul`, `gronn` og `svart`. Bytt `egne=False` til `egne=True` og kjør cellen. Nå bruker alle ukene målingene deres.

::: {#egne .ukekode prosjekt="sorteringskarusell" program="maalinger"}
:::

<details>
<summary>Hvis en runde ikke vil være med</summary>

- Stopp robotprogrammet. Åpne [Port View](data.md#port-view) på EV3, velg grader på C og drei fra 0 til 1 for hånd. Går motortelleren opp 90°, bruker dere `fortegn = 1` i robotprogrammet. Går den ned 90°, bruker dere `fortegn = -1`.
- La `sperre = -1` stå når dere tar opp hele runder. Da er alle plassene åpne.
- De tre siste målingene ved hvert stopp må gi samme farge. En kode dere ikke har skrevet inn, blir `ukjent`.

Med `egne=False` er dere tilbake til eksempelmålingene. Skriv på figurene hvilke målinger som er simulerte.

</details>

## Uke 10 · Hvilke observasjoner består begge kontrollene?

**Finn observasjonene der både fargen og plassen er tillatt.** I «Felles start» sorterte dere plater etter to egenskaper. Her er det én observasjon fra skiva som skal plasseres i diagrammet hver gang.

### Les av skiva før dere innfører en sperre

Start med nullmerket under sensoren. Tegn inn brikkene på papirskiva. Bruk eksempelrunden eller deres egen runde med alle stopp åpne.

Legg [papirskiva](ark/sorteringskarusell.pdf) ved siden av loggen.

::: {#python-10 .ukekode prosjekt="sorteringskarusell" program="uke10"}
:::

Sammenlign første og siste rad. Hvordan kan plassen være den samme når motorvinkelen er så forskjellig?

Følg ett felt om gangen. Sammenlign motorvinkel, plassnummer på skiva og farge. Sjekk returen til 0. I utskriften står fargene som `rod`, `bla`, `gul`, `gronn`, `svart`, `tom` og `ukjent`.

Hver rad gir et par (farge, plass). Hele samlingen av observasjoner i runden er universet deres. Bruk **radnummeret** som navn på observasjonen. Da kan dere også holde de to avlesningene på plass 0 fra hverandre.

### Spill av runden med nye regler

Nå er rød og blå tillatt, og plass 10 er stengt. Bruk disse reglene på loggen. Skriv to biter for hver observasjon, med 1 for ja og 0 for nei.

| Bit | Spørsmål | Mengde |
| --- | --- | --- |
| Første | Er fargen tillatt? | $F$ |
| Andre | Er plassen åpen? | $Å$ |

Vis ett par dere vil godkjenne og ett dere vil avvise. Tegn et Venn-diagram med radnumrene. Hvilke observasjoner ligger i snittet $F\cap Å$? Hvor plasserer dere en observasjon med usikker farge?

**Behold loggen og diagrammet.** Finn en rad der bare én av kontrollene er oppfylt. En slik rad kan bli nyttig når dere skal teste en regel.

## Uke 11 · Kan én rad avsløre en feil i regelen?

**Finn et moteksempel, rett regelen og vis at rettelsen virker.** Som i «Felles start» om en sperret rapport er det nok med én mulig situasjon der forslaget gir feil svar.

### Fra kravet til åtte rader

En brikke skal godkjennes akkurat når den har tillatt farge **og** står på en åpen plass. La $r$ bety rød, $b$ blå og $a$ åpen plass. Funksjonen `forslag` bruker uttrykket

$$
r\lor(b\land a).
$$

1. Bruk [tabellhjelpen](tabell.md) til å lage alle åtte rader med egne kolonner for krav og forslag. Fyll ut kravet først.
2. Merk kombinasjonene som én brikke ikke kan gi. Finn en **mulig** rad der forslaget bryter kravet. Sjekk også hva som skjer med tom og ukjent.
3. Skriv full disjunktiv normalform (DNF) fra kravkolonnen. Lag ett «og»-uttrykk med alle variablene for hver sann rad. Knytt uttrykkene sammen med «eller». Skriv en rettelse på papir.

### Prøv den gamle og den nye regelen på samme logg

Forutsi svarene for **rød på 10**, **ukjent på 3** og **blå på 0**. Med egen karusell legger dere blå på 0 og rød på 10 før dere tar opp `runde2`. Prøv ukjent bare i tabellen. Eksemplene bruker to tenkte oppsett med ulike tomme plasser. På deres egen skive beholder dere de andre brikkene der de er. Sjekk plassene mot det dere selv så på pekeren.

Sett nå `kontroll = True` for å lese den nye runden. Sperren gjelder når dere vurderer loggen. Finn først svarene fra det gamle forslaget. Lagre dem før dere retter `return`-linjen og kjører samme kontroll en gang til.

::: {#python-11 .ukekode prosjekt="sorteringskarusell" program="uke11"}
:::

**Vis avgjørelsen** med lys eller et ja/nei-kort. Ta vare på sannhetstabellen, moteksemplet og forskjellene før og etter retting.

## Uke 12 · Finnes det et hopp som alltid virker?

**Lag et kart over alle lovlige hopp.** Nå avgjør landingsplassen om dere får hoppe. Fargen på en eventuell brikke har ingen betydning for pilene i kartet.

### Fra plass til plass på papir

Dere kan hoppe **+2 eller +5** felt framover. Dere får passere plass 10, men ikke lande der. Etter plass 11 kommer plass 0.

Bruk samme oppsett som for filer og lesere i «Felles start». Tegn én rad per åpen plass $s$ og én kolonne per hopp $h$. La $L(s,h)$ bety «hoppet fra $s$ med lengde $h$ lander på en åpen plass».

Fyll inn målplassen når $L(s,h)$ er sann. Skriv en strek ellers. Husk at 0 er en plass. Tegn en pil for hver utfylte rute og merk pila med hopplengden.

Velg ett hopp fra tabellen. Sjekk landingsplassen med `%`, som gir resten etter divisjon med 12. Er plassen åpen?

::: {#python-12 .ukekode prosjekt="sorteringskarusell" program="uke12"}
:::

### Hva endres når dere bytter rekkefølge på kvantorene?

Les [tabellen](tabell.md) først på tvers og så nedover. Undersøk påstandene

$$
\forall s\,\exists h\,L(s,h)
\qquad\text{og}\qquad
\exists h\,\forall s\,L(s,h).
$$

I hvilken av påstandene får dere velge et nytt hopp for hver startplass? Formuler begge med egne ord og gi en begrunnelse eller et moteksempel for hver.

**Ta vare på tabellen og grafen.** Dere skal bruke pilene til å finne en korteste vei i uke 14.

## Uke 13 · Hvor mange hopp tar en runde?

**Finn ut når skiva kommer tilbake til 0 hvis alle hopp er like lange.** Åpne alle plassene for denne undersøkelsen. Denne uka prøver dere også hopp på tre felt.

### Forutsi den første returen

Som for pekeren i «Felles start» bruker vi resten etter deling. Fra plass 0 er plassen etter $k$ hopp på $h$ felt lik resten når $kh$ deles på 12.

Forutsi første retur for $h=2$, $3$ og $5$. Prøv så `hopp = 2`, `hopp = 3` og `hopp = 5`. Utskriften starter med steg 0. Tell hoppene fram til neste 0 i kolonnen for plass, og sammenlign med papirskiva.

::: {#python-13 .ukekode prosjekt="sorteringskarusell" program="uke13"}
:::

### Hvorfor kommer skiva tilbake akkurat da?

Prøv først en skive med 15 felt og hopp på 6. Euklids algoritme gir

$$
15=2\cdot6+3,\qquad 6=2\cdot3+0.
$$

Største felles divisor er 3. For å komme tilbake må 15 dele $6k$. Dermed må 5 dele $2k$. Hva er det minste positive heltallet $k$ som oppfyller dette?

Bruk samme resonnement på skiva med tolv felt. **Samle resultatene** i én rad per hopplengde med rester, besøkte plasser og både observert og beregnet periode. Må dere innom alle plassene for å komme tilbake til 0?

## Uke 14 · Korteste vei til plass 3

**Finn ut om en stengt plass gjør veien til 3 lengre.** Nå kan dere igjen velge mellom +2 og +5 for hvert hopp. Et hopp teller som én kant uansett lengde.

### Finn rutene før dere prøver dem

Bytt ut bryterkodene fra «Felles start» med plassnummer. Gjør [BFS og DFS for hånd](sok.md) fra 0 med +2 før +5 i begge søkene.

1. Tegn de to søketrærne når alle plassene er åpne. Følg foreldrene fra 3 tilbake til 0 i hvert tre og sammenlign veiene.
2. Gjenta med plass 10 stengt. Sjekk pilene mot grafen fra uke 12.
3. Skriv en korteste vei for hvert av de to tilfellene. Bruk nivåene i bredde-først-søket til å begrunne at det ikke finnes en vei med færre hopp.

### Stemmer stoppene med planen?

Bruk `sperret = set()` med alle plasser åpne og `sperret = {10}` med plass 10 stengt. Skriv **hopplengdene** i `rute`. Eksempelvis betyr `rute = [5, 2]` først fem og så to felt fram. Erstatt eksemplet med deres egen rute.

::: {#python-14 .ukekode prosjekt="sorteringskarusell" program="uke14"}
:::

Noter forventede stopp før dere prøver ruta. La en annen i gruppa følge hoppene på papirskiva eller sammenlign med et opptak av karusellen. Før opp faktisk plass ved hvert stopp og motorvinkel der dere har den. Marker første avvik eller dokumenter samsvar. Hva kan en papirprøve fortelle dere om slark?

**Med egen karusell** åpner dere [robotprogrammet](robot/sorteringskarusell.py) igjen. Velg `forsok = 3` og skriv hopplengdene i `rute`. Bruk `sperre = 10` når plass 10 er stengt. Kall opptaket `rute`. Skriv plassene dere så ved pekeren i `rute` under [Egne målinger](#opptak), og bruk de samme hoppene i kodevinduet over.

**Vil dere velge rute på en annen måte?** Undersøk hva som endres hvis dere vil dreie færrest mulig felt totalt.

## Vis fram regelen og ruta

Si om målingene er egne eller simulerte. Bruk moteksemplet fra uke 11 til å vise hva dere rettet i fargeregelen. Forklar én periode fra uke 13 og bruk søketrærne til å begrunne rutevalgene. Vis de forutsagte stoppene ved siden av kontrollen og forklar eventuelle avvik.

**Til hver enkelt** · Hvorfor kan en brikke bli avvist selv om stoppet er lovlig?

<details>
<summary>Om modellen og bildekilder</summary>

Bygger på [LEGO Education, Robot Arm H25](utstyr/dreiefot.md). Tilpasset og tegnet av Andrey Chesnokov, Brick Studio · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [LDraw-deler og lisenser](https://github.com/aacchhee/ev3-models/blob/main/ldraw/AUTHORS.md).

</details>
