# Ferja mellom to kaier

[Prosjektvalg](../valg.md) · [Opptak og CSV](../data.md)

~~~text
V (0) |   bak 2 [ lasteplass med øye 3 ] foran 1   | H (1)
      |========= rette sideføringer ===============|
                      B og C
              fram →         ← tilbake
~~~

Bruk [Robot Educator](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/BUILD.md) med motorer på B og C fra ett 45544, **begge** trykksensorene, én fargesensor og fem ledninger. Se LEGO Educations [frontbryter](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/touch/BUILD.md) og [fargefeste](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/color-front/BUILD.md), tegnet på nytt av Brick Studio med LDraw. Bakfeste, lasterom og kaier er tilpasninger uten ferdig offentlig byggeguide. Bruk ferdig rigg eller [papirferja](../ark/D3.pdf).

**Mål den virkelige banen.** Papirlengden sier ingenting om avstanden mellom bryterkontaktene. Med motorene frakoblet merker dere samme punkt på bilen ved første kontakt i hver ende. Mål mellom merkene i mm begge veier. Noter også hjulvinklene. Læreren må kontrollere frigang, stoppstrekning og bryterutslag før en tur kan godkjennes. Bruk bare farge-ID i dette forsøket. RGB krever et eget opptak.

1. Legg ut 60–80 cm blått papir som bakgrunn, to rette føringer og to faste kaier. Fronten peker mot H hele tiden. Sjekk uten motordrift at hver kai treffer og slipper riktig bryter. Les 1 og 2 hver for seg. Ved feil, begge inne eller uklar posisjon, stopp.
2. Gi ulv, geit, kål og tom bunn hver sin tydelige farge. Les farge-ID på 3 flere ganger for hver. Registrer `ulv`, `geit`, `kaal` eller `tom`. Hvis to svar blandes eller ID mangler, bruk `ukjent` og bli ved kai. Kontroller tom bunn etter hver lossing.
3. Bruk bare godkjent styreprogram med egen tidsgrense og stopp. Kontroller avgangskai, last og reglene i [D3](../D3.md) før dere bekrefter med midtknappen. Last for hånd ved stillstand. Bonden følger alltid med. Ingen snuing. Sjekk at avgangsbryteren slipper. Ved normal tur skal bare bryteren på **målsiden** bekrefte ankomst og stanse turen.
4. Endre tilstandskoden først når riktig ankomst er bekreftet. Ved tidsavbrudd, manglende kontakt eller motstridende signal, stopp og behold siste bekreftede kode. Sjekk plasseringen før ny prøve. Logg tid, brytere, last, kode før hendelsen og hva som skjedde. Løsne aldri en fastkjørt ferje under drift.
