# Målinger fra Brick Studio

Bruk én original CSV per forsøk. Behold filnavnet fra nedlastingen. Skriv ned hva dere endret og hvilken port som hører til hvilken sensor. Ta vare på originalen sammen med forsøksnotatene.

## Fra opptak til graf

1. Koble til i [Brick Studio](https://aacchhee.github.io/brickstudio/). Velg **Registrer data**. Slå på de kanalene dere trenger. Bruk samme sensormodus i programmet og opptaket.
2. **Bare registrer** måler uten å kjøre elevprogrammet. **Kjør kode og registrer** kjører også programmet. Tidsgrensen avslutter også programmet.
3. La EV3 bli ferdig. Velg **Oppdater → Lagre CSV**. Ved brutt forbindelse kan dere koble til igjen og hente et ferdig opptak. Et avbrutt opptak kan være ufullstendig. Unngå å åpne og lagre originalen i et regneark.
4. Åpne [prosjektet deres](../valg.md) og bruk [Python og målinger](../data.md). Startprogrammet velger riktige kanaler og skjuler kontrollen. Unngå en samlet visning av alle kanalene før dere har skrevet ned forutsigelsen. Bruk bare den simulerte prøveturen nedenfor på den generelle øvingssiden.

## Hva må vi måle selv?

| Prosjekt | Velg i opptaket | Suppler i forsøket |
| --- | --- | --- |
| Fjellkartlegging og bilderekonstruksjon | B°, C°, reflektert lys 3, `row, col, ready` · 25 ms, 300 s | Tre filer med hvert sitt nullpar, 121 stopp per fil. Sjekk at `v_ready` ender med to 2-tall. |
| Lysfølger | Trykk 1, omgivelseslys 3, B°, C°, `ready, ferdig` · 50 ms, 330 s | Fire filer med egne nullpar. Behold returen. |
| Kjørelengde | Ultralydavstand og begge hjulvinklene | Noter pådrag, kjøretid, stoppmåte og målebåndavstand for hver tur. |
| Merker og smuss | Reflektert lys og begge hjulvinklene | Knytt lyset til kjørelengde og lag jevne avstandsintervaller. |
| Robotens fart | Ultralydavstand og begge hjulvinklene | Mål hjulomkrets. Undersøk manglende ekko og tidssteg før dere beregner fart. |
| Transportbånd | Reflektert lys 3 og 4, C°, `fart, vei, godkjent` · 25 ms, 60 s | Bruk [C1.py](https://github.com/aacchhee/ev3-models/blob/main/robots/paper-conveyor/C1.py). Ta én fil per fart. Vent med spor 4 til kontrollen. |
| Bølgepuls og stående bølger | Film håndhjulet og snora. La motoren stå uten kabel. | Noter opptaksfrekvens, målestokk, toppene ved A og B, retur, knuter og ti runder. |
| Sorteringskarusell | Farge-ID 3, C°, `place, ready, ferdig`, hendelser · 50 ms, 270 s | Noter fortegn, plassnumre og sperrer. |
| Ferje | Trykk 1 og 2, farge-ID 3, B°, C° | Velg variabler og hendelser etter [typen tur](../utstyr/ferje.md). Skill mellom tomt og ukjent. |

[Opptaksformatet](https://github.com/aacchhee/ev3-libs/blob/38ce01c76bef76bb4656650c05bfa3a154b5de54/CAPTURE.md) bruker komma mellom kolonnene. `elapsed_ms` angir slutten på en avlesningsrunde. Et valgt intervall er et ønske. Sensorene avleses etter tur. Endring i motorvinkel regnes fra første måling. Loggen lagrer avlesninger. Valg i et program, avviste trekk og forsøksbetingelser krever egne notater.

## Prøv uten utstyr

[Simulert prøvetur](simulert-tur.csv) har et lengre tidssteg og én avstand på 2550 mm. Finn dem i [Fra EV3 til graf](ev3.qmd). Denne serien egner seg til feilsøking. Se [Robotens fart](../robotens_fart.md) for en hel tur.

## Bygg prosjektutgaven med CTM

Vanlig `quarto render` i `spring27` virker uten utvidelsen og viser veien til lokal Python. For interaktive sider trenger dere Quarto (prøvd med 1.11.10) og [pyodide-interaktiv med måleleser](https://github.com/Erasmus-CTM/pyodide-interaktiv/tree/7f028b1fa3c3a62332b2d957526ce2f6e6436640). Fra `spring27` kan dere installere den prøvde utgaven slik i en ny kopi av prosjektet med Bash.

```sh
git clone https://github.com/Erasmus-CTM/pyodide-interaktiv.git ../../pyodide-interaktiv
git -C ../../pyodide-interaktiv switch --detach 7f028b1fa3c3a62332b2d957526ce2f6e6436640
git clone https://github.com/Erasmus-CTM/ctm-libs.git ../../ctm-libs
git -C ../../ctm-libs switch --detach 2330f5c63bcf9867701567a44ee05a9f33e2e702
mkdir -p _extensions
cp -R ../../ctm-libs/_extensions/ctm-libs ../../pyodide-interaktiv/_extensions/pyodide-interaktiv _extensions/
quarto preview --profile ctm
```

Profilen bygger kodevinduene i `nett/` fra de samme programmene og eksempeldataene som brukes i lokal Python. Velg `quarto render --profile ctm` for å bygge hele nettstedet og kjør deretter `python vis_nett.py`. Åpne adressen i terminalen. Serveren deler bare den bygde mappa på egen maskin. Nettleseren trenger tilgang til nettet for å hente Python og kodevinduet. For den separate øvingssiden kan dere kjøre `quarto preview maalinger/ev3.qmd` fra samme mappe.

Installer [pakkene til Python](../data.md) før lokal kontroll. Fra `spring27`, kjør `python -m unittest discover -s tester`. For «Robotens fart» er absolutt toleranse ved sammenligning av simulerte opptak og ferdige tabeller 10⁻⁹ i de oppgitte enhetene.
