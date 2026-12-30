# Papir i bevegelse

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

Bruk den ferdig monterte papirskanneren. Skriv ut [kartet](../ark/fjellkartlegging.pdf), [bildet](../ark/bilderekonstruksjon.pdf) eller [mønsteret](../ark/transportband.pdf) på matt A4, én side om gangen ved 100 %. Mål kontrollstreken. Den skal være 100 mm.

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
| Begge 50 mm-merkene | Ved valseakselen når arket er på plass |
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
