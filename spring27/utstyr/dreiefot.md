# Én dreiefot, to måter å måle på

[Lysfølger i Brick Studio](https://aacchhee.github.io/brickstudio/?view=guides&robot=light-follower&lang=nb) · [Sorteringskarusell i Brick Studio](https://aacchhee.github.io/brickstudio/?view=guides&robot=sorting-carousel&lang=nb)

## Bygg og første måling

Legg like 2 mm tykke pappbiter under alle åtte røde føtter. Før et papir under den loddrette akslingen. Den skal gå fri gjennom hele bevegelsen. Sjekk med motorene frakoblet. Koble dem til igjen før dere slår på EV3 og åpner Port View. La motorene stå i ro uten kjørende program når dere leser av nullpunktet.

Robotprogrammet velger selv hva som skal måles. Bruk **Tilbake** på EV3 for å avbryte.

### Start lysfølgeren

Åpne [robotprogrammet til Lysfølger](../robot/lysfolger.py) i Brick Studio.

1. Hold løkken på B utenfor tannhjulene. Prøv begge aksene for hånd. Åpne [Port View](../data.md#port-view) på EV3 og velg grader på C. Hold hodet vannrett og drei det sakte mot bryteren til port 1 akkurat viser 1. Merk av stillingen. Drei 5° tilbake. Nå skal port 1 vise 0, og C skal ha endret seg med −15°. Stopp ellers.
2. Sett `forsok` til 1 eller 2 for hvert sitt sveip, 3 for nettet eller 4 for ett kontrollsteg. For kontrollsteget setter dere `a0` og `b0` til et indre nettpunkt (bruk vinklene fra utskriften) og `a1` og `b1` til målet innenfor ±60° sving og ±40° vipp. Prøv først (0, 0) til (15, 0). Minst én vinkel må endres mer enn 2°.
3. Start med vannrett hode ved første kontakt med bryteren. Velg **Kjør kode og registrer**. Når lyset blir oransje, drei bort fra bryteren innen 10 s. Still øverste tall (C) mellom −18 og −15 og nederste (B) på 0 ±1. Slipp mekanismen, trykk midtknappen innen 22 s fra programstart og slipp innen 24 s.
4. Vent til hodet har kommet tilbake og programmet er ferdig. Gå så tilbake til [prosjektet](../lysfolger.md#opptak).

### Start karusellen

Åpne [robotprogrammet til Sorteringskarusell](../robot/sorteringskarusell.py) i Brick Studio.

1. Skriv ut skiva i 100 %. Kontrollstreken må være 100 mm på `sorteringskarusell.pdf` og 50 mm på `disc.svg`. Fest skiva med 0 mot EV3 og kontroller at den går fritt tre runder med brikkene på.
2. Åpne [Port View](../data.md#port-view) på EV3 og velg fargekode på 3 og grader på C. Legg på brikkene som i byggeveiledningen og les av de tomme plassene 2, 4, 7 og 9. Alle skal gi samme kode, 6 eller 7. Sett `tom` til denne koden. Ved behov dekker dere de tomme feltene med matt hvitt papir og måler på nytt. Drei så skiva fra 0 til 1 for hånd. Sett `fortegn = 1` hvis C øker med 90°, og `fortegn = -1` hvis C synker med 90°. Stopp ved andre utslag.
3. Sett `forsok = 1` for en kalibreringsrunde. For faste hopp bruker dere `forsok = 2` med hopplengden i `hopp` og antallet i `ganger`. For en egen rute bruker dere `forsok = 3` og legger hopplengdene i `rute`. Behold `sperre = -1` unntatt når dere prøver ruta med plass 10 stengt. Da setter dere `sperre = 10`.
4. Still inn 0 fra 11. Velg **Kjør kode og registrer**. Når lyset blir oransje, bekreft med midtknappen innen 12 s fra programstart og slipp innen 14 s. Noter plassene dere ser, også ved retur til 0. Gå så tilbake til [prosjektet](../sorteringskarusell.md#opptak).

## Oppsett

På [lysfølgeren](../lysfolger.md) sitter sensoren på den bevegelige armen. På [sorteringskarusellen](../sorteringskarusell.md) står sensoren stille mens brikkene dreier forbi. Velg oppsettet som passer til det dere vil måle.

## Lysfølger · Hvor peker sensoren?

~~~text
                lys fra bordlampe
                  ↙
          [øye 3] ↕ β  vippeledd B
              │
         dreiefot C ↔ α       1 nullbryter
         ─────────────────    klossen står i ro
~~~

Finn fram en bordlampe, to gradskiver, to visere og tape. Sett fargesensoren på 3 til **omgivelseslys**. Dreiefoten på C svinger mot høyre og venstre. Vippeleddet på B retter sensoren opp eller ned.

### Finn null og mål forholdet mellom vinklene

1. Sett gradskiva på den faste ramma rundt svingaksen og viseren på den roterende foten. Merk første kontakt på 1 som 0°. Ved 5°, 65° (rett fram) og 125° er α lik −60°, 0° og +60°. C avtar når α øker. På vippaksen fester dere skiva på støtten og viseren på hodet. Merk vannrett som 0°. Vipp litt for hånd og merk retningen som øker B med +.
2. Les av begge motortellerne når sensoren peker rett fram og ligger vannrett. Skriv ned disse nullverdiene.
3. Prøv én akse om gangen. Bruk gradskiva til å finne hvor mange motorgrader som svarer til én grad på armen. Sjekk −3° på C per grad sving og +5° på B per grad positiv vipp.

For å finne vinkelen på armen trekker dere nullverdien fra motortelleren og deler på forholdet dere målte. Ta med fortegnet. Prøv regnestykket på en vinkel dere kan lese av på gradskiva.

### Følger lystoppen med lampa?

Sjekk at ledningene ligger fritt og at bevegelsen holder seg innenfor stopperne. Kjør det automatiske sveipet langs én akse. La motoren flytte hodet mellom punktene. 

- Vent til avlesningen er stabil ved hvert stopp. Sjekk at sensoren peker dit dere ventet.
- Flytt lampa og gjenta sveipet. Hvor er toppen nå? Hvis kurven er flat eller måleren går i metning, endrer dere avstanden eller skjermer for sidelys med svart papir.
- Merk av lampas plass og la den stå der. Unngå å kaste skygge på sensoren. Kjør til samme vinkel fra begge sider. Hvor stor forskjell gir slarken?

## Sorteringskarusell · Hvilken plass står under sensoren?

~~~text
           fast fargesensor 3
                    ↓
        11         [0]         1    ← fast nullmerke ved 0
          ╲         │         ╱
             skive på motor C
~~~

Fest [tolvdelingen](../ark/sorteringskarusell.pdf) på lett kartong med fire avtakbare festeputer. Bruk en skive på 144 mm i diameter. Sett en fast peker ved null og plasser lysflekken 56 mm fra sentrum.

**Sjekk at skiva kan dreie fritt med strømmen av.** Foten til karusellen har akselstøtten fra robotarmen, men mangler stopperen som begrenser svingen på armen. Den opprinnelige robotarmen kan ikke gå hele runder. Rett opp skjevheter og fest løse brikker før dere starter.

### Sjekk ett felt, så en hel runde

Med 12 tenner mot 36 gir 90 motorgrader 30 grader på skiva, akkurat ett felt. Hvilket felt kommer etter 0 når telleren øker, 1 eller 11?

Noter fortegnet og sammenlign vinkelen med plassnummeret ved alle tolv stopp. Treffer dere fortsatt null etter flere runder? Stans hvis skiva forskyver seg.

### Hva ser sensoren på en tom plass?

Legg på og ta av brikker mens skiva står stille. Fordel åtte brikker på de tolv plassene. På bordet kan dere bruke fargede papirlapper.

Velg **farge-ID på 3**. Noter hvilken kode dere får for hver farge og for de fire tomme plassene. Skriv `ukjent` hvis dere er usikre på en avlesning.

<details>
<summary>Deler og byggeveiledninger for lysfølgeren og karusellen</summary>

Begge oppsettene bygger på Robot Arm H25 fra LEGO Education. Følg byggeveiledningen for deres prosjekt.

- **Lysfølgeren** bruker ett 45544-sett, to motorer, én fargesensor, én trykksensor og fire ledninger. Festet med vippeledd bruker i tillegg tre vinkelbjelker 32526 og fire tannhjul 3649 med 40 tenner. Andre fester må gi samme to vinkler.
- **Karusellen** bruker dreiefoten fra ett 45544-sett, én motor, én fargesensor, én trykksensor uten kabel som støtte og to ledninger. Bygg åtte brikker etter veiledningen og la fire plasser stå tomme.

</details>

Dreiefoten bygger på [Robot Arm H25](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt1462fd6a67d57cc5/5f8801e9722f2a15c7ba2511/ev3-model-core-set-robot-arm-h25.pdf?locale=en-us). Brikkene bygger på [Color Sorter](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltc07cd1e69ab4c867/5f8801f31e95ad78fa1e8bac/ev3-model-core-set-color-sorter.pdf?locale=en-us). Skiva og sensorbrua er tilpasset dette forsøket.
