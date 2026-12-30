# Les en bølge fra et opptak

[Prosjektvalg](../valg.md) · [Opptak og CSV](../data.md)

~~~text
                   A           B                  fast ende
skyvestang ↕  ─────┼───────────┼─────────────────────┤
              0    linjal i samme plan               L
                   kamera rett mot planet
~~~

Prinsippet kommer fra [Dragon Builders, 2020](https://liga.robotika.sk/?id-assignment=74&id-team=213&page=solution). En veiv overfører rotasjon til en stang som beveger seg på tvers av snora. Den justerbare varianten er planlagt med ett 45544, motor og ledning, solid underlag, sikring og skjerming, lett elastisk snor, fast endefeste, linjal, to merker og kamera på stativ. Slaglengdene 16, 32 og 48 mm beskriver mulig geometri. Ingen av dem er godkjent som driftsinnstilling.

**La riggen stå frakoblet.** Ny byggeguide, vern, fester og drift må godkjennes. Bruk observasjonstabellene eller godkjente opptak. Ved en frigitt målestasjon tar dere egne målinger etter stasjonens instruks. Behold samme frie lengde og strekk gjennom begge delene.

I den digitale modellen sitter en mellomstor motor på A. Én motorrunde skal gi tre veivrunder motsatt vei. Hullet for veivpinnen bestemmer slaglengden. Sjekk dette mot merkene i filmen. Et tidsmerke i en CSV kan ikke alene vise hvilket bilde som hører til. Behold bildetall, målestokk og egne observasjoner også uten motorfil.

1. I [Tracker Online](https://opensourcephysics.github.io/tracker-online/) eller en spiller som viser enkeltbilder, bruk originalvideoen. Gå ett bilde om gangen. Sjekk [opptaksfrekvensen](https://opensourcephysics.github.io/tracker-website/help/videos.html) i en del med konstant frekvens. Sakte avspilling kan ha en annen frekvens. Hvis bilder er hoppet over, bruk pålitelige tidsstempler eller velg et annet opptak.
2. Legg null ved venstre ende. Les av to kjente merker i samme plan. Del pikselavstanden på avstanden i meter for å få `px_per_m`. Kontroller med et tredje merke. Bruk $x$ mot høyre og utslag positivt opp fra hvilelinja. Noter bilde, posisjon og utslag når samme pulstopp passerer A og B. Skjul returen i en egen fil. Skill bevegelsen langs snora fra utslaget til ett punkt.
3. Finn et annet opptak med et mønster som holder seg i flere svingninger. Se etter små utslag gjennom **hele** perioden. Sjekk skalaen på nytt. Tell hele veivrunder per motoromdreining fra merkene på video og vinkelloggen over samme periode. Kontroller at én veivrunde gir én svingning. Ved uklare knuter, skiftende strekk eller ukjent bildehastighet, behold filene og bruk simulert serie.
