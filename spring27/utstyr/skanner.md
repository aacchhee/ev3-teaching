# Papir i bevegelse

[Papirskanner i Brick Studio](https://aacchhee.github.io/brickstudio/?view=guides&robot=paper-scanner&lang=nb) · [Transportbånd i Brick Studio](https://aacchhee.github.io/brickstudio/?view=guides&robot=paper-conveyor&lang=nb)

## Bygg og første måling

Bruk fire like 1 mm tykke pappbiter under beina. Før vogna og valsene gjennom hele bevegelsen for hånd med motorene frakoblet. Prøv bryteren. Ingen kabel skal strammes. Legg forkanten på arket inntil begge dekkene med trykksiden opp. La sensor 2 være fri. Etter trinn 68 legger dere stiv glatt kartong på 210 × 254 × 0,5 mm midt over begge rampene. Legg den korte kanten 48 mm før valseakselen. Støtt den ytre kanten på to faste stabler på ca. 97 mm. Fest kartongen til støttene. Sjekk 7–8 mm mellom linsa og arket gjennom hele bevegelsen. Stopp hvis arket bøyer seg eller hekter.

Mål arklengden og trekk fra 50 mm. Merk av denne avstanden fra akselen på begge sider av kartongen. For 297 mm blir det 247 mm fra akselen eller 55 mm fra ytterkanten. Sammenlign **begge bakhjørnene** med merkene når arket stopper. Slik kan dere sjekke matingen selv om føringen dekker en strek på arket.

På skanneren må dere før hvert forsøk, også etter Tilbake, stille B for hånd 4 mm fra første elektriske kontakt med 1. Kontroller at bryteren er ute. På transportbåndet forblir vogna låst. Prøv to ganger med automatisk innmating. Trykk Tilbake ved spørsmålet om 50 mm. Ved jevnt avvik øker dere `tillegg` med antall mm som mangler, eller trekker fra det som er for mye. Hold dere innenfor 3–20 mm. Legg inn arket på nytt og sjekk igjen. Stopp ved sluring eller skjevhet. Bekreft med høyre knapp innen 10 s bare hvis begge hjørnene treffer innen 1 mm.

- **Kart og bilde.** Skyv vogna til bryter 1 akkurat slår inn, og trekk den 4 mm tilbake. Åpne [A1_B2.py](https://github.com/aacchhee/ev3-models/blob/main/robots/paper-scanner/A1_B2.py) fra Modellfiler i Brick Studio. Velg grader på B og C, reflektert lys på 3 og variablene `row`, `col` og `ready`, 25 ms og 300 s. La hendelser stå av. Skann kartet én gang og samme bilde to ganger. Legg inn arket på nytt før hver skanning og behold tre ulike filer. Finn nullparet fra første stabile stopp og mål endringen i grader per 10 mm. Les fila med `les_kart` eller `vis_bilde` med `kilde="egen"`. Gjenta ved manglende eller doble stopp. Dere trenger 121 ulike ruter og minst to avsluttende målinger med `v_ready = 2`.
- **Transportbånd.** Koble fra B i begge ender. Sett på begge låsene og bruk kabelen fra B på 4. Last ned [C1_kurs.py](../kode/C1_kurs.py). Velg **Åpne kode** i Brick Studio. Kursversjonen legger til en sluttkontroll i byggeveiledningens program. Velg **Kjør kode og registrer**, reflektert lys på 3 og 4, grader på C og variablene `fart`, `vei` og `godkjent`. Bruk 25 ms og 60 s uten hendelser. Ta én fil med `fart = 10` (A) og én med `fart = 20` (B). Sjekk at de to siste radene har `v_godkjent = 1`. Vent med å se lyskurven fra 4 til dere har skrevet ned anslaget. Ta av sensor 4 og festet og fjern begge låsene før dere kobler til B igjen.

Bruk `A1_B2.py` under **Modellfiler** for kart og bilde og bare `C1_kurs.py` for transportbåndet. Kontroller portene. Velg **Kjør kode og registrer**. Start med midtknappen og avbryt med Tilbake. Lagre hele CSV-fila uendret. Velg egen fil i [måleveiledningen](../data.md). Gjenta ved manglende avlesninger. Bruk simulerte data hvis forsøket stopper.

## Oppsett

I [Fjellkartlegging](../fjellkartlegging.md) og [Bilderekonstruksjon](../bilderekonstruksjon.md) leser skanneren ett punkt om gangen. På [transportbåndet](../transportband.md) sitter målehodet i ro mens arket passerer to sensorer. Se på skissen ovenfra. Hvordan må arket ligge for at begge sensorene skal lese det samme sporet?

~~~text
bryterside     ↑ forkant inn først           høyre kant
    |          valser C og papirføringer           |
    |          ↑ arkets bevegelse                  |
    |          4   bare på transportbåndet         |
    |          ↑   mål mellom lysflekkene          |
    |←62,4 mm→ 3   fast ved båndet, ellers på vogn |
~~~

## Før arket går inn

Bygg papirskanneren etter veiledningen. Skriv ut [kartet](../ark/fjellkartlegging.pdf), [bildet](../ark/bilderekonstruksjon.pdf) eller [mønsteret](../ark/transportband.pdf) på matt A4, én side om gangen ved 100 %. Mål kontrollstreken. Den skal være 100 mm.

Legg arket rett under føringene over begge dekkene. Se at verken ledningen eller papirkanten løfter målehodet. Hold fingrene unna valsene. Stans ved skjev mating, fastkjøring eller strekk i kabelen.

<details>
<summary>Utstyr til den delte skanneren</summary>

- Ett 45544 og ett ekstra hjul med felg 56908 og dekk 41897.
- Fem ledninger, to på 25 cm, to på 35 cm og én på 50 cm.
- Linjal og matt A4-papir.
- Til transportbåndet trenger dere i tillegg en EV3-fargesensor.

</details>

## Kart og bilde · Finn riktig rute

Én feil ved starten kan flytte alle punktene i bildet. Kontroller derfor plasseringen før dere leser av hele arket.

| Hva ser dere etter? | Hvor skal det være? |
| --- | --- |
| Begge bakhjørner | Ved merkene på kartongen etter 50 mm mating |
| Midten av første rad | 178 mm fra forkanten |
| Midten av første kolonne | 12,4 mm fra brytersiden |
| Midtsporet | 62,4 mm fra brytersiden |
| Avstand mellom nabosentre | 10 mm i begge retninger |

### Fra avlesning til plass på arket

1. Sjekk vogn B, mating C, nullbryter 1, arkdetektor 2 og reflektert lys på 3. Treffer vogna samme merke når den går tilbake til null?
2. Bruk en løs kopi av gråtrappa. Mål de fem feltene i samme høyde og sjekk at dere kan skille dem fra hverandre. Høydetallene gjelder bare fjellkartet.
3. Ta én stabil verdi ved hvert stopp. Sjekk tid, rad og kolonne mot motorvinklene og kontroller ytterfeltene.

Hodet leser annenhver rad baklengs. Nummerer etter **sted** på arket. Venstre kolonne er alltid 0, også når hodet kommer dit sist. Har dere 11 ulike punkter i hver av de 11 radene? Gjenta skanningen hvis kantene er forskjøvet.

## Transportbånd · Følg samme merke to ganger

Koble fra B og lås vogna. Sensor 3 leser først, så sensor 4. Bruk arket med to svarte referansemerker med 30 mm mellom sentrene og et grått felt. Analysen leter etter akkurat disse to merkene.

### Før opptaket

- Sjekk at begge lysflekkene treffer midt i sporet, med samme målehøyde.
- Mål avstanden mellom flekkene langs sporet. På tegningen er den 72 mm. Bruk deres eget mål i programmet.
- Velg reflektert lys på begge sensorer. Mål det samme svarte og hvite feltet under hver av dem. Skriv ned egne referanser for hver sensor.

### Én fil og én klokke

Start [opptaket](../data.md) før første merke. Fortsett til hele gråfeltet har passert begge sensorene. Behold begge kanalene i én originalfil med samme tidsnull. En tidsforskjell forsvinner hvis dere nullstiller klokka idet merket når hver sensor.

Velg et tidsvindu med hvitt papir både før første merke og etter gråfeltet. Avslutt vinduet for hver sensor før arkkanten når den. Vent med å vise kanal 4 til dere har skrevet ned anslaget.

[Velg prosjekt](../valg.md) · [Opptak og CSV](../data.md)

<details>
<summary>Om skanneren og kildene</summary>

Skanneren har egne føringer og sensorfester. Den bygger på [Javier O. Cordero Pérez, University of Puerto Rico at Arecibo](https://github.com/Cuperino/LEGO-EV3-Image-Scanner). Se [bilder av rammen, sidene, sensorene og kablene](https://github.com/Cuperino/LEGO-EV3-Image-Scanner/tree/master/Instructions) fra originalen (CC BY 4.0).

</details>
