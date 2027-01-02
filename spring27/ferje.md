# Ferje

[Ferje i Brick Studio](https://aacchhee.github.io/brickstudio/?view=guides&robot=farmers-ferry&lang=nb)

**Hvor få turer trenger bonden for å få ulven, geita og kålen trygt over elva?**

Bonden har plass til én av dem om gangen. Blir ulven og geita igjen på samme bredd uten bonden, går det galt. Det samme gjelder geita og kålen. Dere skal løse gåten slik en datamaskin kan gjøre det, med en regel for hva som er trygt og et kart over alle mulige turer. Underveis undersøker dere også om to ferjer med ulike rutetider kan dele én kai.

[Velg prosjekt](valg.md) · [Ferje, skisse og brytere](utstyr/ferje.md) · [Brikker](ark/ferje.pdf) · <a href="notatboker/ferje.ipynb" download>Jupyter-notatbok</a> · [Kjør og mål](data.md)

![Ferje med et gult kort i lasteplassen, en lav bryter foran og en høy bak](bilder/ferje.png)
*Kortet i lasterommet viser hvem som blir med bonden. Bryterne foran og bak viser hvilken kai ferja er i kontakt med.*

## Før dere begynner

**Målingen.** En LEGO-ferje går mellom venstre og høyre kai. En trykkbryter i hver ende viser 1 når ferja ligger inntil kaia, og ellers 0. En fargesensor leser kortet i lasterommet og viser hvem som er med. Målingene forteller hva ferja gjorde. Selve ruta finner dere med papirbrikker.

**Matematikken.** Hvor alle er, skriver vi med fire sifre i rekkefølgen bonde, ulv, geit, kål. Sifferet 0 betyr venstre side, og 1 betyr høyre. Alle starter i `0000` og skal til `1111`. Tar bonden med seg geita først, får vi `1010`.

Det finnes bare $2^4=16$ slike koder, og ikke alle er trygge. Tegn en prikk for hver trygge kode og en pil for hver lovlige tur. Da har dere en **graf**, og gåten handler om å finne den korteste veien fra `0000` til `1111`. Slike problemer hører til **diskret matematikk**. I stedet for å derivere teller vi, sorterer og undersøker tilfeller.

| Uke | Spørsmål | Matematikk |
| ---- | ----------- | ------------ |
| 10 | Hvem kan være igjen på samme bredd? | Mengder og koder med 0 og 1 |
| 11 | Når får ferja gå? | Logikk og sannhetstabell |
| 12 | Hvilke turer er mulige fra hver bredd? | Kvantorer og grafer |
| 13 | Kan to ferjer dele en kai? | Perioder og største felles divisor |
| 14 | Hva er den korteste ruta? | Bredde-først-søk |

## Kom i gang

Hver uke har et eget kodevindu her på siden. Klikk i koden og trykk **Shift + Enter**. Dere kan gå rett til uka dere jobber med. Ta med egne valg fra forrige uke ved å skrive dem inn i det nye vinduet.

<details>
<summary>Egne målinger · hvilken kai og hvilken last?</summary>

Bruk [skissen og opptaksvalgene for ferja](utstyr/ferje.md). Velg trykk foran på 1, trykk bak på 2 og farge-ID på 3. Sjekk at hver kai treffer og slipper riktig bryter. Last og loss for hånd ved full stans.

Med **Bare registrer** kan dere prøve 50 ms og notere hendelser selv. Med **D3.py** tar dere også opp motorgrader på B og C. Velg 20 ms og 80 s med hendelser for én prøve eller 50 ms og 510 s uten hendelser for seks rundturer. Velg programvariablene som står i skissen.

Mål fargekodene for tom bunn og for hver av de tre brikkene. Sett `kilde = "egen"` og legg de målte kodene inn i `farger`. Med hvit bunn og rødt, gult og blått kort kan oppsettet for eksempel se slik ut hvis målingene stemmer.

~~~python
farger = {6: "tom", 5: "ulv", 4: "geit", 2: "kaal"}
~~~

Simuleringen har egne koder. Andre svar blir `ukjent`. Sjekk at sensoren ser tom bunn etter lossing. Er avlesningene usikre eller riggen opptatt, behold råfilene og fortsett med `kilde = "sim"` og papirferja.

</details>

<details>
<summary>Egne logger i uke 10 og 11 · valg, avvisning og ankomst</summary>

Ta ett opptak per prøve. Noter både hva dere valgte og hvilken beslutning som ble tatt. Et hjul som står stille, forteller ikke om noen har avvist et valg.

**Med egne notater**

Legg ett par i `proever` per opptak. Første del er filnavnet. Andre del er en liste med hendelser i tidsrekkefølge. Dette eksemplet viser ett valg ved kai.

~~~python
proever = [
    ("prøve 1.csv", [(200, 1, "0000", "tom")]),
]
~~~

Hver hendelse har fire opplysninger i rekkefølge. De er tid i ms fra opptaksstart, hendelseskode, tilstand før hendelsen og last. Behold alle fire bitene i tilstanden. Sjekk at notatkodene svarer til hendelsene ved stasjonen.

| Kode | Hendelse |
| --- | --- |
| 1 | Valg av last |
| 2 | Avvisning |
| 3 | Beskjed om avgang |
| 4 | Meldt ankomst |
| 5 | Tidsavbrudd |

**Med markører i opptaket**

Hvis opptaket inneholder [markører med alle fem tilstandsvariablene](data.md) og kodene i tabellen, bruker dere en tom notatliste, for eksempel `("prøve 1.csv", [])`. Med `D3.py` velger dere også `feilkode` og `ferdig`. Bruk `kontrollproever` til de nye forsøkene etter forutsigelsen i uke 11.

Med avslutningsfeltene skal de to siste måleradene vise `v_feilkode = 0`. Et avvist valg har merkene 1, 2 og `v_ferdig = 2`. En fullført tur har merkene 1, 3, 4 og `v_ferdig = 1`.

**Stemmer hendelsene med bryterne?**

Finn nærmeste måling for hver hendelse. Hvis to avlesninger ligger like nær eller den nærmeste er mer enn 75 ms unna, må dere avklare tidspunktet. Avgangsbryteren skal være inne fra valg til beslutning. Ved en overfart skal den slippe før riktig målbryter går fra 0 til 1. Sjekk at fargekoden holder seg helt fram til kontakt med målkaia.

Ved tidsavbrudd, brudd i loggen eller feil etter ankomst er forsøket ufullstendig. Behold originalfila og siste bekreftede kode. Prøv videre på papir hvis dere er usikre på hvor ferja er.

</details>

## Uke 10 · Hvem kan være igjen på samme bredd?

**Lag en oversikt over alle trygge plasseringer av bonden, ulven, geita og kålen.** Når dere senere foreslår en overfart, skal dere kunne slå opp om det blir trygt på begge sider av elva.

### Fra bryter til elvebredd

Finn en prøve fra hver kai i [tabellen med last og brytere](kode/sim_ferje.csv). En bryter viser 1 når den er trykket inn. Bakre bryter hører til venstre kai (V) og fremre til høyre kai (H). Hvilke verdier ser dere når ferja ligger ved V?

Hver prøve viser et valg ved kai. Om ferja faktisk kom fram, er et annet spørsmål.

::: {#python-10 .ukekode prosjekt="ferje"}
[Last ned ferje.py](kode/ferje.py){download="ferje.py"}
:::

Legg [brikkene](ark/ferje.pdf) ved siden av utskriften. Velg en rad og vis hvor ferja ligger og hva som er om bord. Regelen dere skal teste i Python, brukes bare på datamaskinen. Den siste uka finner dere ruta med papir og brikker.

Bruk fargeprøvene fra brikkene og den tomme bunnen, eller les kolonnen «Last» i simuleringen. Hvorfor trenger dere å skille mellom `tom` og `ukjent`?

### Beskriv begge bredder med fire biter

Vi skriver bitene i rekkefølgen **B**onde, **U**lv, **G**eit, **K**ål. Hver bit er 0 på venstre side og 1 på høyre. I `1100` er bonden og ulven på høyre side. Tegn begge bredder. Er det trygt å la de to andre bli igjen?

Prøv en annen plassering ved å endre sifrene i `kode = "1100"`. Behold anførselstegnene, også når koden begynner med 0. Skriv deretter alle 16 mulige koder.

### Finn de to farene

I «Felles start» plasserte dere plater i et Venn-diagram. Her skal dere plassere de 16 kodene i diagrammet. Før opp to farebiter ved siden av hver kode.

- Første farebit er 1 hvis ulven og geita er på samme bredd uten bonden.
- Andre farebit er 1 hvis geita og kålen er på samme bredd uten bonden.

Hver fare gjelder også hvis den tredje lasten er der. Hvilke koder havner i begge mengdene? Hvilken mengdeoperasjon gir dere de trygge kodene?

**Behold diagrammet, de to forbudte mengdene og lista med trygge koder.** Neste uke trenger dere både en trygg start og en måte å undersøke slutten av en foreslått tur på.

## Uke 11 · Når får ferja gå?

**Lag en regel for avgang og finn ut hva som skal til for å bekrefte en ankomst.** Det er mulig å ha valgt en lovlig tur og likevel bli stående uten en ny bekreftet posisjon.

### Prøv avgangsregelen på papir

Start ved en bekreftet kai i en trygg tilstand. Bonden må alltid være med og kan ha med høyst én annen. `tom` betyr at bonden reiser alene. Bruk to utsagn.

| Utsagn | Betydning |
| --- | --- |
| $p$ | Lastvalget er kjent og tilgjengelig på avgangssiden. |
| $q$ | Begge bredder er trygge i den foreslåtte sluttkoden. |

Forslaget i Python er $p\lor q$. Skriv med ord hva dere krever for å tillate avgang. Bruk [tabellhjelpen](tabell.md) til å lage en sannhetstabell med krav og forslag, og skriv full disjunktiv normalform (DNF) med ett «og»-ledd for hver godkjente rad.

Som i «Felles start» om sperrede rapporter holder det med ett moteksempel. Kan dere vise et slikt tilfelle med brikkene? Ved ukjent last finnes ingen bekreftet sluttkode. Avvis valget før dere vurderer flytting.

### Sjekk alle radene i Python

Bytt verdiene i `p, q = True, False` til dere har prøvd alle fire kombinasjonene. I tabellen kan dere bruke 1 for `True` og 0 for `False`. Ta vare på det første resultatet. Rett så `return`-linjen i `forslag` og prøv alle radene på nytt.

::: {#python-11 .ukekode prosjekt="ferje" program="avgang"}
[Last ned avgang.py](kode/avgang.py){download="avgang.py"}
:::

### Hvilken hendelse kan endre koden?

Skriv først hvilke hendelser dere tror kan endre den bekreftede koden. Tenk på hva dere vet når ferja får klarsignal, og hva dere vet når den andre kaia melder kontakt.

Sett nå `kontroll = True` og les hver prøve for seg. I utskriften er «Før» den siste bekreftede koden. Tegn en ny kolonne «Etter» på papir.

Med `"raa"` ser dere hendelsene fra [forsøksnotatene](kode/sim_ferje_notat_kontroll.csv) sammen med bryterverdiene. Den ferdige [prøveloggen](kode/sim_ferje_kontroll.csv) for `"sim"` er kortere. Der ser dere valgene og utfallet av overfartene.

1. Finn avgangssiden og sjekk lastvalget. Se særlig etter en last på feil side.
2. Finn en fullført tur. Hvilken bryter skal gå fra 0 til 1 for å bekrefte ankomsten?
3. Finn et tidsavbrudd i den simulerte serien. Bruk `kilde = "raa"` eller `kilde = "sim"` til denne delen. En avbrutt tur gir ingen ny bekreftet kode. Hva skal da stå i «Etter»?

**Vis ett godkjent og ett avvist valg** med brikkene. Ta vare på regelen, sannhetstabellen og kodene før og etter hver hendelse.

## Uke 12 · Hvilke turer er mulige fra hver bredd?

**Lag en graf der dere kan følge en hel reise, én lovlig overfart om gangen.** En trygg plassering sier hvor alle er. Nå må dere også vise hvordan de kan komme dit.

### Fyll ut én rad per trygg kode

Ta fram de trygge kodene fra uke 10. Bruk samme [tabelloppsett](tabell.md) som for filer og lesere i «Felles start». La hver rad være en trygg tilstand $s$ og lag fire kolonner for valgene tom, ulv, geit og kål.

Velg en trygg `kode`. Programmet viser hvilken bit bonden ville fått etter en tur. Fyll ut raden selv.

::: {#python-12 .ukekode prosjekt="ferje" program="bytt_bredd"}
[Last ned bytt_bredd.py](kode/bytt_bredd.py){download="bytt_bredd.py"}
:::

1. Finn bondens side. Er den valgte passasjeren tilgjengelig der?
2. Snu bondens bit og eventuelt biten for passasjeren som blir med. Slå opp den foreslåtte sluttkoden i lista fra uke 10.
3. Skriv målkoden bare når turen er lovlig. Sett en strek i de andre rutene.

Gjør det samme med resten av radene. Tegn en pil fra startkode til målkode for hver lovlige tur. Skriv lasten på pila, også når bonden reiser alene.

### Finnes det ett valg som alltid virker?

La $L(s,a)$ bety at valget $a$ er lovlig fra tilstand $s$. Undersøk begge påstandene.

$$
\forall s\,\exists a\,L(s,a)
\qquad\text{og}\qquad
\exists a\,\forall s\,L(s,a).
$$

Formuler dem med egne ord. Hvilken påstand kan dere avkrefte med én rad som bare inneholder streker? Når trenger dere et moteksempel i hver kolonne?

**Lagre tabellen, begrunnelsene og grafen.** I uke 14 skal dere finne veien fra `0000` til `1111` ved å følge pilene.

## Uke 13 · Kan to ferjer dele en kai?

**Lag en rutetabell der to ferjer kan bruke samme kai uten å komme i veien for hverandre.** La brikkene ligge denne uka. Nå er det tidene som gjentar seg, slik plassene i minnet gjentok seg i «Felles start».

### Hvor lang tid tar en rundtur?

Åpne [ankomster og avganger](kode/sim_ferje_kai.csv) fra en egen turserie uten last. I utskriften står alle tidene i sekunder.

<details>
<summary>Egen tomtur · hva må være med i opptaket?</summary>

Bruk et eget opptak med tom bunn og begge bryterne. Legg filnavnet i `tomtur`. Start før første kontakt med V og få med hele rundturer tilbake til V.

Rutetidsprogrammet bruker seks hele rundturer. Det gir 13 ankomster med første kontakt ved V og 12 avganger. Med en manuell tidsserie velger dere `rundturer` før forsøket, minst to. Simuleringen har tre rundturer.

</details>

::: {#python-13 .ukekode prosjekt="ferje" program="rutetabell"}
[Last ned rutetabell.py](kode/rutetabell.py){download="rutetabell.py"}
:::

Finn først tiden fra avgang ved den ene kaia til ankomst ved den andre. Hvor lenge ligger ferja i ro før neste avgang? Finn så tiden mellom påfølgende ankomster til V. Hvor stort er spennet mellom den korteste og den lengste rundturen?

Figuren bruker **ruteminutter**. Velg hvor mange sekunder i opptaket ett ruteminutt skal svare til. Rund av til en fast periode i hele ruteminutter. Bytt ut 12 i `periode_v = 12` med perioden deres og sammenlign med ferja i rad 2. Hva går tapt når dere erstatter flere målte rundturer med én fast periode?

### Kan ferjene ankomme samtidig?

Gå tilbake til `periode_v = 12` og `start = 10`. Nå bruker alle gruppene den samme modellen. Ankomstene ved felles kai er gitt i ruteminutter ved

$$
a_1=4+12n,\qquad a_2=10+18m,
$$

der $n,m=0,1,2,\ldots$. Marker ankomstene på en tidslinje. Finn første felles ankomst og hvor lenge det er til mønsteret gjentar seg. Flytt så den andre ferjas første ankomst til `start = 11` og kjør på nytt.

For begge starttidene skal dere begrunne hva som skjer også etter at figuren slutter. Skriv en ligning for samtidighet og undersøk om største felles divisor av periodene deler forskjellen mellom starttidene. Vis divisjon og rest som i «Euklids algoritme» og «Felles skriver».

**Et eksempel med andre perioder** kan hjelpe. For 8 og 6 får vi

$$
8=1\cdot6+2,\qquad 6=3\cdot2+0.
$$

En forskjell på 3 kan ikke skrives som $8n-6m$, som alltid er partall. Mønsteret gjentar seg etter $8\cdot6/2=24$ minutter. Generelt deler dere produktet av periodene på største felles divisor.

### Er kaia ledig når neste ferje kommer?

Hver ferje bruker kaia i to minutter fra ankomst $a$, altså i intervallet $[a,a+2)$. En ferje som ankommer ved 6, bruker kaia fram til 8. En ny ankomst ved 7 gir overlapp. Ved 8 er kaia ledig.

Undersøk begge starttidene igjen med liggetiden tegnet inn. Velg så selv en starttid for den andre ferja som gir plass til begge. Sjekk også møtet mellom slutten av én periode og begynnelsen på den neste.

**Ta vare på målevariasjonen og tidslinjene.** Forklar hvorfor den valgte løsningen holder for alle turer i modellen.

**Vil dere prøve en forsinkelse?** Hvor mye kan den ene ferja bli forsinket før det blir kø ved kaia?

## Uke 14 · Korteste rute for bonden

**Finn en rute fra `0000` til `1111` og vis at ingen kan klare det med færre turer.** Bruk grafen fra uke 12. Som i «Felles start» skal dere følge bitene som endrer seg langs hver pil. Hvilke biter kan skifte samtidig her?

### Let i bredden og i dybden

Gjør [BFS og DFS for hånd](sok.md). I begge søk velger dere naboene i stigende kodeorden. Tegn de to søketrærne. Følg foreldrene tilbake fra målet og sammenlign rutene.

På hvilket nivå i bredde-først-søket finner dere målet? Bruk nivåene til å begrunne minste antall turer.

### Følg planen med brikkene

Lag én rad per tur før dere flytter brikkene. Skriv startkode, last, målkai, forventet bryter og forventet sluttkode. La én i gruppa følge ruta med papirferja og en annen bekrefte hvilken kai ferja har nådd. Skriv startkoden og deretter én kode per ankomst i `rute`. Sjekk at antall turer stemmer med planen.

::: {#python-14 .ukekode prosjekt="ferje" program="turplan"}
[Last ned turplan.py](kode/turplan.py){download="turplan.py"}
:::

Sammenlign planen med det dere observerer, eller med loggen fra ferja hvis dere har et opptak av ruta. Marker første avvik eller dokumenter samsvar. Husk at bare den riktige målbryteren kan bekrefte ankomst i en målelogg.

### Hva om geita ikke får bli med tilbake?

Fjern alle pilene der geita går fra høyre til venstre. Behold de andre pilene. Gjenta søket fra `0000` og begrunn om målet fortsatt kan nås. Hvis dere ikke kommer fram, hvordan viser dere at dere har undersøkt alle mulighetene?

## Vis fram overfarten og rutetabellen

Forklar datakilden og vis hvordan avgangsregelen virker på ett av valgene. Bruk grafen og søketrærne til å begrunne ruta. Vis forventede koder og kontrollen med eventuelle avvik. Bruk tidslinjen fra uke 13 til å forklare når to ferjer kan dele kai.

**Til hver enkelt** · Hvorfor kan en trygg sluttkode likevel være et ulovlig neste steg?

## Egne målinger {#opptak}

{{< include nett/_hjelp/ferje.md >}}

<details>
<summary>Om modellen og bildekilder</summary>

Bygger på [LEGO Education, Robot Educator](utstyr/bil.md). Tilpasset og tegnet av Andrey Chesnokov, Brick Studio · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [LDraw-deler og lisenser](https://github.com/aacchhee/ev3-models/blob/main/ldraw/AUTHORS.md).

</details>
