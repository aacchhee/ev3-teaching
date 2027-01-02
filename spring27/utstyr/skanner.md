# Papir i bevegelse

[Papirskanner i Brick Studio](https://aacchhee.github.io/brickstudio/?view=guides&robot=paper-scanner&lang=nb) · [Transportbånd i Brick Studio](https://aacchhee.github.io/brickstudio/?view=guides&robot=paper-conveyor&lang=nb)

## Bygg og første måling

Bruk fire like 1 mm tykke pappbiter under beina. Før vogna og valsene gjennom hele bevegelsen for hånd med motorene frakoblet. Prøv bryteren. Ingen kabel skal strammes. Legg forkanten på arket inntil begge dekkene med trykksiden opp. La sensor 2 være fri. Etter trinn 68 legger dere stiv glatt kartong på 210 × 254 × 0,5 mm midt over begge rampene. Legg den korte kanten 48 mm før valseakselen. Støtt den ytre kanten på to faste stabler på ca. 97 mm. Fest kartongen til støttene. Sjekk 7–8 mm mellom linsa og arket gjennom hele bevegelsen. Stopp hvis arket bøyer seg eller hekter.

Mål arklengden og trekk fra 50 mm. Merk av denne avstanden fra akselen på begge sider av kartongen. For 297 mm blir det 247 mm fra akselen eller 55 mm fra ytterkanten. Forleng begge merkene med faste teipbiter utenfor arket før dere legger det inn. Sammenlign **begge bakhjørnene** med merkene når arket stopper. Slik kan dere sjekke matingen selv om føringen dekker en strek på arket.

### Sjekk motorene og bryteren på skanneren

Koble til motorene igjen. Åpne [Port View](../data.md#port-view) på EV3 og velg grader på B og C.

1. Flytt vogna 10 mm bort fra bryteren og drei papiret 10 mm i materetningen, begge deler for hånd. B og C skal begge øke med omtrent 102°.
2. Skyv vogna sakte mot bryteren til port 1 akkurat viser 1. Merk av stillingen på ramma.

### Prøv innmatingen

Koble til motorene igjen også på transportbåndet. Velg programmet fra prosjektsiden dere skal bruke.

Før hvert forsøk, også etter Tilbake, stiller dere vogna 4 mm fra merket. Bryteren skal være ute. På transportbåndet forblir vogna låst. Legg arket inn på nytt hver gang.

1. Start robotprogrammet. Trykk og slipp midtknappen innen 8 s. Arket går inn 50 mm og stopper.
2. Sammenlign begge bakhjørnene med merkene. Trykk **Tilbake** når EV3 spør `50 mm? Hoyre`.
3. Gjør det samme én gang til. Er avviket jevnt, øker dere `tillegg` med antall mm som mangler, eller trekker fra det som er for mye. Hold dere innenfor 3–20 mm. Stopp ved sluring eller skjevhet.

Noter verdien av `tillegg`. Åpner dere robotprogrammet på nytt, må dere skrive inn verdien igjen. Prøv innmatingen på nytt etter hver justering.

Ved selve målingen trykker og slipper dere høyre knapp innen 10 s, men bare hvis begge hjørnene treffer innen 1 mm.

### Gjør klar målingen

- **Kart og bilde.** Skann kartet én gang og samme bilde to ganger. Legg inn arket på nytt før hver skanning.
- **Transportbånd.** Koble fra B i begge ender. Sett på begge låsene og bruk kabelen fra B på 4. Ta ett opptak med `fart = 10` og ett med `fart = 20`. Når dere er ferdige, tar dere av sensor 4 og festet og fjerner begge låsene før dere kobler til B igjen.

Robotprogrammet til [Fjellkartlegging](../robot/fjellkartlegging.py), [Bilderekonstruksjon](../robot/bilderekonstruksjon.py) eller [Transportbånd](../robot/transportband.py) åpnes i Brick Studio og velger selv hva som skal måles. Trykk og slipp midtknappen innen 8 s for å starte. Avbryt med Tilbake.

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
3. Følg hodet over de to første radene. Stopper det 11 ganger i hver rad?

Hodet leser annenhver rad baklengs. Programmet nummererer etter **sted** på arket. Venstre kolonne er alltid 0, også når hodet kommer dit sist. Gjenta skanningen hvis kantene er forskjøvet.

## Transportbånd · Følg samme merke to ganger

Koble fra B og lås vogna. Sensor 3 leser først, så sensor 4. Bruk arket med to svarte referansemerker med 30 mm mellom sentrene og et grått felt. Analysen leter etter akkurat disse to merkene.

### Før opptaket

- Sjekk at begge lysflekkene treffer midt i sporet, med samme målehøyde.
- Mål avstanden mellom flekkene langs sporet. På tegningen er den 72 mm. Bruk deres eget mål i programmet.
- Mål det samme svarte og hvite feltet under hver av dem. Skriv ned egne referanser for hver sensor.

### Én klokke for begge sensorene

Begge sensorene måles i samme opptak. Hva ville skjedd med tidsforskjellen hvis hver sensor startet sin egen klokke idet merket nådde den?

[Velg prosjekt](../valg.md)

<details>
<summary>Om skanneren og kildene</summary>

Skanneren har egne føringer og sensorfester. Den bygger på [Javier O. Cordero Pérez, University of Puerto Rico at Arecibo](https://github.com/Cuperino/LEGO-EV3-Image-Scanner). Se [bilder av rammen, sidene, sensorene og kablene](https://github.com/Cuperino/LEGO-EV3-Image-Scanner/tree/master/Instructions) fra originalen (CC BY 4.0).

</details>
