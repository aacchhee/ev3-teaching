# Sorteringskarusell

[Sorteringskarusell i Brick Studio](https://aacchhee.github.io/brickstudio/?view=guides&robot=sorting-carousel&lang=nb)

**Hvor få hopp trenger karusellen for å komme fra plass 0 til plass 3 hvis den ikke får stoppe på plass 10?**

En rund skive har tolv plasser med fargede brikker, nummerert fra 0 til 11. En motor dreier skiva, og en fast sensor leser fargen på brikken foran seg. Først skal dere lage en regel for hvilke brikker som skal godkjennes. Så skal dere finne den korteste ruta når skiva bare kan hoppe 2 eller 5 plasser fram om gangen, og én plass er stengt.

[Velg prosjekt](valg.md) · [Dreiefot og skisse](utstyr/dreiefot.md) · [Skive](ark/sorteringskarusell.pdf) · <a href="notatboker/sorteringskarusell.ipynb" download>Jupyter-notatbok</a> · [Kjør og mål](data.md)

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

Hver uke har et eget kodevindu her på siden. Klikk i koden og trykk **Shift + Enter**. Dere kan gå rett til uka dere jobber med. Ta med egne valg fra forrige uke ved å skrive dem inn i det nye vinduet.

Python leser observasjoner og prøver logiske uttrykk. Hold forslagene i programmet adskilt fra styringen av skiva.

<details>
<summary>Egne opptak · fargekoder, motorgrader og observerte stopp</summary>

Følg [skissen for karusellen](utstyr/dreiefot.md). Sjekk at skiva går fritt med strømmen av. Legg på og ta av brikker når skiva står stille. Stans hvis skiva forskyver seg i forhold til pekeren.

**Hva ser sensoren?**

Med `D1.py` registrerer dere grader på C, farge-ID på 3, variablene `place`, `ready` og `ferdig` og hendelser. Velg 50 ms og 270 s. De siste tre målingene i ro ved hvert stopp skal ha samme ID. Sjekk at alle tomme plasser gir samme kode, 6 eller 7, og sett `tom` i `D1.py` til den koden. Ukjente avlesninger beholder dere som `ukjent`.

Skriv de målte kodene i `farger`. Eksemplet `{5: "rod", 6: "tom"}` passer hvis prøvene gir 5 for rødt og 6 for tom plass. Legg inn de andre kodene dere har identifisert.

**Hvor langt er ett felt?**

Mål motorgrader per felt og skriv verdien med fortegn i `grader`. Drei for hånd fra 0 til 1 med **Bare registrer**. For +90° på C bruker dere `fortegn = 1` i `D1.py` og `grader = 90` her. For −90° bruker dere `fortegn = -1` og `grader = -90`. Stopp ved andre utslag. Still 0 fra 11 igjen før start.

Sett `kilde = "egen"`. I `runder` skriver dere ett par for første runde. Legg til et nytt par når dere skal sjekke regelen i uke 11. Et par består av filnavnet og lista over plasser dere faktisk leste av. Begynn ved 0, gå gjennom de elleve andre plassene og avslutt ved 0.

**Sjekk loggen fra D1.py**

Bruk `forsok = 1` og `sperre = -1` for begge kalibreringsrundene. Det skal være ett stoppmerke med `event = 1` per besøk, også ved start og retur til 0. Se etter minst to sluttrader med `v_ferdig = 1`. Sammenlign stoppene med avlesningene ved pekeren.

I uke 14 bruker dere `rutefil` og `observerte` for å sjekke egne stopp mot hoppene dere valgte. Ved feil på skiva eller manglende utstyr, bevar målingene og fortsett med `kilde = "sim"` og papirskiva. Merk kilden.

</details>

## Uke 10 · Hvilke observasjoner består begge kontrollene?

**Finn observasjonene der både fargen og plassen er tillatt.** I «Felles start» sorterte dere plater etter to egenskaper. Her er det én observasjon fra skiva som skal plasseres i diagrammet hver gang.

### Les av skiva før dere innfører en sperre

Start med nullmerket under sensoren. Tegn inn brikkene på papirskiva. Bruk [eksempelrunden](kode/sim_sorteringskarusell.csv) eller deres egen kalibreringsrunde med alle stopp åpne.

Legg [papirskiva](ark/sorteringskarusell.pdf) ved siden av loggen.

::: {#python-10 .ukekode prosjekt="sorteringskarusell"}
[Last ned sorteringskarusell.py](kode/sorteringskarusell.py){download="sorteringskarusell.py"}
:::

Sammenlign første og siste rad. Hvordan kan plassen være den samme når motorvinkelen er så forskjellig?

Følg ett felt om gangen. Sammenlign motorvinkel, plassnummer på skiva og farge. Sjekk returen til 0. I fila brukes navnene `rod`, `bla`, `gul`, `gronn`, `svart`, `tom` og `ukjent`.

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

Forutsi svarene for **rød på 10**, **ukjent på 3** og **blå på 0**. Ved egen kalibrering kan dere legge blå på 0 og rød på 10. Hold alle plassene åpne under selve kalibreringsrunden og prøv ukjent bare i tabellen.

Sett nå `kontroll = True` for [den nye runden](kode/sim_sorteringskarusell_kontroll.csv). Sperren gjelder når dere vurderer loggen. Finn først svarene fra det gamle forslaget. Lagre dem før dere retter `return`-linjen og kjører samme kontroll en gang til.

::: {#python-11 .ukekode prosjekt="sorteringskarusell" program="fargeregel"}
[Last ned fargeregel.py](kode/fargeregel.py){download="fargeregel.py"}
:::

**Vis avgjørelsen** med lys eller et ja/nei-kort. Ta vare på sannhetstabellen, moteksemplet og forskjellene før og etter retting.

## Uke 12 · Finnes det et hopp som alltid virker?

**Lag et kart over alle lovlige hopp.** Nå avgjør landingsplassen om dere får hoppe. Fargen på en eventuell brikke har ingen betydning for pilene i kartet.

### Fra plass til plass på papir

Dere kan hoppe **+2 eller +5** felt framover. Dere får passere plass 10, men ikke lande der. Etter plass 11 kommer plass 0.

Bruk samme oppsett som for filer og lesere i «Felles start». Tegn én rad per åpen plass $s$ og én kolonne per hopp $h$. La $L(s,h)$ bety «hoppet fra $s$ med lengde $h$ lander på en åpen plass».

Fyll inn målplassen når $L(s,h)$ er sann. Skriv en strek ellers. Husk at 0 er en plass. Tegn en pil for hver utfylte rute og merk pila med hopplengden.

Velg ett hopp fra tabellen. Sjekk landingsplassen med `%`, som gir resten etter divisjon med 12. Er plassen åpen?

::: {#python-12 .ukekode prosjekt="sorteringskarusell" program="enkelthopp"}
[Last ned enkelthopp.py](kode/enkelthopp.py){download="enkelthopp.py"}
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

::: {#python-13 .ukekode prosjekt="sorteringskarusell" program="fast_hopp"}
[Last ned fast_hopp.py](kode/fast_hopp.py){download="fast_hopp.py"}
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

::: {#python-14 .ukekode prosjekt="sorteringskarusell" program="hopprute"}
[Last ned hopprute.py](kode/hopprute.py){download="hopprute.py"}
:::

Noter forventede stopp før dere prøver ruta. La en annen i gruppa følge hoppene på papirskiva eller sammenlign med et opptak av karusellen. Før opp faktisk plass ved hvert stopp og motorvinkel der dere har den. Marker første avvik eller dokumenter samsvar. Hva kan en papirprøve fortelle dere om slark?

Med karusellen velger dere `forsok = 3` i `D1.py` og skriver hopplengdene i `rute`. Bruk `sperre = -1` for åpne plasser og `sperre = 10` for stengt plass 10. Lagre én fil per rute. Velg riktig fil og bruk de samme hoppene i [kodevinduet](#python-14).

**Vil dere velge rute på en annen måte?** Undersøk hva som endres hvis dere vil dreie færrest mulig felt totalt.

## Vis fram regelen og ruta

Oppgi kilde. Bruk moteksemplet fra uke 11 til å vise hva dere rettet i fargeregelen. Forklar én periode fra uke 13 og bruk søketrærne til å begrunne rutevalgene. Vis de forutsagte stoppene ved siden av kontrollen og forklar eventuelle avvik.

**Til hver enkelt** · Hvorfor kan en brikke bli avvist selv om stoppet er lovlig?

## Egne målinger {#opptak}

{{< include nett/_hjelp/sorteringskarusell.md >}}

<details>
<summary>Om modellen og bildekilder</summary>

Bygger på [LEGO Education, Robot Arm H25](utstyr/dreiefot.md). Tilpasset og tegnet av Andrey Chesnokov, Brick Studio · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [LDraw-deler og lisenser](https://github.com/aacchhee/ev3-models/blob/main/ldraw/AUTHORS.md).

</details>
