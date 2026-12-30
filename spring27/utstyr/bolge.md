# Les en bølge fra et opptak

I [bølgeoppgaven](../bolger.md) følger dere først en puls langs ei snor. Deretter skal dere finne punktene som nesten står stille i en stående bølge. Hvor må kameraet stå for at avstandene på skjermen skal stemme med avstandene langs snora?

~~~text
                   A           B                  fast ende
skyvestang ↕  ─────┼───────────┼─────────────────────┤
              0    linjal i samme plan               L
                   kamera rett mot planet
~~~

Arbeid med video eller observasjonstabellene. La riggen stå frakoblet. Velg opptak med samme frie snorlengde og samme strekk i begge forsøkene. Da har dere et grunnlag for å sammenligne bølgefartene.

## Hvor lang tid går det mellom bildene?

Åpne originalvideoen i [Tracker Online](https://opensourcephysics.github.io/tracker-online/) eller en spiller som lar dere gå ett bilde om gangen. Sjekk [opptaksfrekvensen](https://opensourcephysics.github.io/tracker-website/help/videos.html) i en del av opptaket med konstant frekvens.

Hvis kameraet tar 120 bilder i sekundet, varer seks bildeintervaller 0,05 s, også når filmen spilles av sakte. Hvis det mangler bilder, må dere bruke pålitelige tidsstempler eller velge et annet opptak.

## Fra piksler til meter

1. Legg nullpunktet ved venstre ende. Finn to merker med kjent avstand i samme plan som snora.
2. Del avstanden i piksler på avstanden i meter. Det gir antall piksler per meter, `px_per_m` i tabellen og `skala` i programmet.
3. Bruk et tredje merke til å sjekke målestokken. Hvor langt unna ligger det ifølge bildet?

### Følg pulsen

La $x$ øke mot høyre og regn utslag opp fra hvilelinja som positive. Noter bildenummer, posisjon og utslag når **samme topp** passerer A og B. Skill mellom hvor langt toppen har kommet langs snora og hvor langt et bestemt punkt har beveget seg opp eller ned.

Legg observasjonene fra returen i en egen fil. Vent med å se på dem til dere har forutsagt når pulsen kommer tilbake.

### Finn knutene

Velg et opptak der mønsteret holder seg i flere svingninger. Stans filmen når snora ser rett ut. Er alle punktene knuter da? Bla gjennom **en hel periode** og merk bare punktene som har lite utslag hele tiden. Sjekk målestokken på nytt.

Hvis knutene er uklare, strekket endrer seg eller bildefrekvensen er ukjent, behold filene og bruk den simulerte serien.

## Når dere har en motorlogg

Veiva gjør en rotasjon om til en bevegelse på tvers av snora. I modellen sitter en mellomstor motor på A. Én motorrunde gir tre veivrunder i motsatt retning.

Finn start og slutt for **samme tidsrom** i filmen og [vinkelloggen](../data.md). Bruk synlige merker i opptaket. Et tidsmerke i en CSV-fil kan ikke alene fortelle hvilket bilde det svarer til.

Tell hele veivrunder, sammenlign med motorvinkelen og sjekk om én veivrunde gir én svingning. Ta vare på bildetall, målestokk og egne observasjoner også når dere regner med motorvinkler.

[Velg prosjekt](../valg.md) · [Tilbake til bølgeoppgaven](../bolger.md)

<details>
<summary>Om modellen og kilden</summary>

Prinsippet kommer fra [Dragon Builders, 2020](https://liga.robotika.sk/?id-assignment=74&id-team=213&page=solution). Hullet for veivpinnen bestemmer slaglengden. De tre hullene i tegningen svarer til 16, 32 og 48 mm.

Modellen har ett 45544, motor og ledning, et solid underlag med sikring og skjerming, lett elastisk snor og fast endefeste. I opptaket brukes linjal, to merker og kamera på stativ.

</details>
