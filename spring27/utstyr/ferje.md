# Ferja mellom to kaier

[Ferje i Brick Studio](https://aacchhee.github.io/brickstudio/?view=guides&robot=farmers-ferry&lang=nb)

## Bygg og første måling

Til en tur på 700 mm trenger dere to glatte lister på 957 × 12 × 30 mm. Fest dem parallelt med 166 mm mellom innsiden av listene. Mål i begge ender og på midten. Fest bakre kai midt på banen og fremre kai 56 mm til venstre sett bakfra. Start med 933 mm mellom kaiflatene. Bruk malene i byggeveiledningen og sjekk at bryterne treffer før nedre sensorstøtte foran eller kulehjulstøtten bak treffer stoppklossen. Stopp før knappen går i bunn.

1. Velg **Bare registrer** med trykk på 1 og 2, farge-ID på 3 og grader på B og C. Prøv hver bryter både inne og ute. Trill 100 mm mot 1. B og C skal begge øke ca. 205°. Synker begge tilsvarende, sett `mot_h = -1` i `D3.py`. Stopp hvis de er uenige.
2. Velg **Modellfiler → D3.py → Åpne kode**. Bruk `forsok = 0` til å lese hver farge. Trykk og slipp midtknappen innen 15 s når lyset er oransje. Start på nytt for hver avlesning. Prøv hvert kort og tom lomme tre ganger. Erstatt nullene i `tom`, `ulv`, `geit` og `kaal` med fire ulike, stabile koder fra 1 til 7.
3. Velg forsøk i koden. Åpne **Registrer data** på nytt etter at dere har endret programmet. Behold de fem kanalene fra punkt 1 og velg tid, hendelser og variabler for forsøket.

- Én overfart med `forsok = 1` bruker 20 ms og 80 s med hendelser og `b, u, g, k, cargo, feilkode, ferdig`. Bruk siste bekreftede side for hver brikke. La b, u, g og k angi siste side for bonde, ulv, geit og kål (V = 0, H = 1). Legg inn geita på første tur. Bekreft ved kai, vent på oransje lys etter ankomst før dere losser og bekreft tom lomme.
- Seks rundturer uten last med `forsok = 2` og `b = 0` bruker 50 ms og 510 s uten hendelser og med `feilkode, ferdig`. Begynn med begge bryterne ute og skyv ferja inn til V før dere bekrefter. Gjenta ved manglende ankomst.

Kontroller portene. Velg **Kjør kode og registrer**. Bekreft med midtknappen når lyset er oransje og avbryt med Tilbake ved behov. Når forsøket er ferdig, velger dere **Oppdater → Lagre CSV**. Behold hele fila uendret og følg [måleveiledningen](../data.md). Gjenta ved manglende avlesninger. Bruk simulerte data hvis forsøket stopper.

## Oppsett

Hvordan vet dere at ferja har kommet fram? I [ferjeoppgaven](../ferje.md) trenger dere en observasjon som skiller en fullført tur fra et forsøk som stanset på veien. På [papirferja](../ark/ferje.pdf) kan dere spille gjennom hele turen med brikker.

~~~text
V (0) |   bak 2 [ lasteplass med øye 3 ] foran 1   | H (1)
      |========= rette sideføringer ===============|
                      B og C
              fram →         ← tilbake
~~~

Ferja snur aldri. Fronten peker mot H hele tiden. Derfor er det bryteren bak som treffer kaia når ferja kommer tilbake til V.

## Hvor langt er det mellom kaiene?

Legg ut 60–80 cm blått papir som bakgrunn, to rette føringer og to faste kaier. Hvor langt ferja går, avhenger av hvor bryterne får kontakt. Det kan dere måle med to blyantmerker.

1. Med motorene frakoblet skyver dere ferja forsiktig mot hver kai. Sjekk at riktig bryter treffer og slipper. Les av 1 og 2 hver for seg.
2. Merk av samme punkt på ferja ved første kontakt i hver ende. Mål avstanden mellom merkene i mm og gjenta i motsatt retning. Noter hjulvinklene.
3. Sjekk fri plass, stoppstrekning og hvor langt bryterne kan trykkes inn. Stopp hvis begge er inne samtidig eller posisjonen er uklar.

## Hvem er om bord?

Gi ulv, geit, kål og tom bunn hver sin farge. Les av **farge-ID på 3** flere ganger for hver. Noter hvilken kode som betyr `ulv`, `geit`, `kaal` og `tom`. Hvis dere vil undersøke RGB-verdier, gjør dere det i et eget opptak.

Når sensoren gir to ulike svar for samme last eller ID-en mangler, skriver dere `ukjent` og blir ved kai. Hvorfor ville det være feil å tolke en ukjent farge som tom bunn?

## Fra valg til ankomst

Last og loss for hånd mens ferja står stille. Bonden følger alltid med. Sjekk tidsgrensen og stoppfunksjonen før en tur.

| Når | Hva ser dere etter? |
| --- | --- |
| Før avgang | Sjekk kai, last og reglene i [ferjeoppgaven](../ferje.md) før dere bekrefter med midtknappen. |
| På vei ut | Bryteren ved avgangskaia slipper. |
| Ved den andre kaia | Bare bryteren på målsiden skal bekrefte ankomst og stanse turen. |
| Etter lossing | Sensoren viser fargekoden for tom bunn. |

**Endre tilstandskoden først ved bekreftet ankomst.** Ved tidsavbrudd, manglende kontakt eller motstridende signaler stanser dere og beholder siste bekreftede kode. Sjekk plasseringen før neste prøve. Slå av motorene før dere løsner en fastkjørt ferje.

Ta vare på [opptaket](../data.md). For hver hendelse trenger dere tidspunkt, begge bryterverdiene, last, koden rett før hendelsen og hva som skjedde.

[Velg prosjekt](../valg.md) · [Tilbake til ferjeoppgaven](../ferje.md)

<details>
<summary>Deler, fester og kilder</summary>

Ferja bruker [Robot Educator](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/BUILD.md) med motorer på B og C fra ett 45544, begge trykksensorene, én fargesensor og fem ledninger.

Se LEGO Educations [frontbryter](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/touch/BUILD.md) og [fargefeste](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/color-front/BUILD.md), tegnet på nytt av Brick Studio med LDraw. Bakfestet, lasterommet og kaiene er egne tilpasninger til ferja.

</details>
