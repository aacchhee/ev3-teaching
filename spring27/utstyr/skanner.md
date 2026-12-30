# Papir i bevegelse

[Prosjektvalg](../valg.md) · [Opptak og CSV](../data.md)

Bruk en delt, ferdig montert og godkjent R4. Byggegrunnlaget er [Javier O. Cordero Pérez, University of Puerto Rico at Arecibo](https://github.com/Cuperino/LEGO-EV3-Image-Scanner), med [bilder av ramme, sider, sensorer og kabler](https://github.com/Cuperino/LEGO-EV3-Image-Scanner/tree/master/Instructions) (CC BY 4.0). R4 har egne føringer og sensorfester. Den tilpassede byggeveiledningen og automatisk registrering er ennå ikke klare for studentbygging.

Ett 45544, ett ekstra komplett hjul (felg 56908 og dekk 41897), fem ledninger (2 × 25 cm, 2 × 35 cm, 1 × 50 cm), linjal og matt A4. **C1 trenger i tillegg en EV3-fargesensor**. Skriv ut én side om gangen ved 100 %, uten tilpasning. Mål kontrollstreken på 100 mm. Se arket ovenfra med forkanten øverst.

~~~text
bryterside     ↑ forkant inn først           høyre kant
    |          valser C og papirføringer           |
    |          ↑ arkets bevegelse                  |
    |          4   bare C1                         |
    |          ↑   mål mellom lysflekkene          |
    |←62,4 mm→ 3   fast i C1, på vogn i A1 og B2   |
~~~

Legg arket rett under føringene over begge dekkene. Kontroller at verken ledning eller papirkant løfter målehodet. Pass fingrene ved valsene. Stans ved skjev mating, fastkjøring eller strekk i kabelen. Bruk en løs kopi av gråtrappa for å måle alle fem feltene med samme sensorhøyde. Verdiene skal kunne skilles fra hverandre. Høydetallene gjelder bare A1.

## A1 og B2

1. Sjekk vogn B, mating C, nullbryter 1, arkdetektor 2 og reflektert lys 3 mot stasjonens oppsett. Test at nullmerket treffer på nytt. Sjekk at begge 50 mm-merkene står ved valseakselen etter at arket er registrert.
2. Første rad har senter 178 mm fra forkanten. Første kolonne har senter 12,4 mm fra brytersiden. Sjekk midtsporet 62,4 mm og ytterfeltene. Avstanden mellom nabosentre er 10 mm i begge retninger.
3. La skanneren stoppe ved hvert senter. Ta én stabil verdi per punkt med tid, rad og kolonne. Sjekk loggen mot motorvinklene. Ved sikksakk går annenhver rad fra kolonne 10 til 0. Nummerer etter **sted**, slik at venstre kolonne alltid er 0. Kryss av 11 punkter per rad og 11 rader. Gjenta ved forskjøvede kanter.

## C1

Koble fra B og lås vogna før bruk. Bruk kursets to svarte referansemerker med 30 mm mellom sentrene og et grått felt. Et prøveark med fire pulser passer ikke til analysen. Sensor 3 leser først og 4 deretter i samme spor. Bruk reflektert lys på begge. Sjekk faktisk senterlinje mot arket, lik målehøyde, fri mating og avstand mellom flekkene langs sporet (nominelt 72 mm). Mål samme svarte og hvite felt under begge. Noter egne referanseverdier for hver sensor. Start opptaket før første merke og fortsett til hele det grå feltet har passert begge. Velg bare tidsvinduet med hvitt foran første merke og etter feltet, for hver sensor fram til arkkanten. Behold begge kanalene i én originalfil med samme tidsnull. Hold kanal 4 lukket til kontrollen.
