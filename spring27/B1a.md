# B1a · Merker og smuss

**Hvor mye smuss klarer dere å fjerne uten å miste et ekte merke?** Bilen leser papir med en fargesensor. Dere lager en regel som skal finne hvert bredt merke én gang på et nytt ark.

[Velg prosjekt](valg.md) · [Bil og skisse](utstyr/bil.md) · [Øvingsark](ark/B1a.pdf) · [Startprogram](kode/B1a.py) · [Kjør og mål](data.md) · [Prøv B1a i nettleseren](nett/B1a.qmd)

![Fargesensor på høyre side foran hjulet, rett over en stripet prøve](bilder/stripe.png)
*Digital prototype, ikke fysisk prøvd. Hold samme høyde over begge sporene.*

Bygger på [LEGO Education, Robot Educator](utstyr/bil.md). Tilpasset og tegnet av Andrey Chesnokov, Brick Studio · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [LDraw-deler og lisenser](https://github.com/aacchhee/ev3-models/blob/main/ldraw/AUTHORS.md).

**Fire opptak.** Velg reflektert lys på 3 og grader på B og C. Prøv 25 ms og kontroller avstanden mellom målingene. Fyll inn målt `omkrets_mm` og fortegn (+1 når telleren øker langs sporet). I `ark` skriver dere først paret for øvingsarket og så paret for det nye arket. Hvert par har ren stripe først. Bruk `("min fil.csv", 12)` hvis lysflekken passerte nullmerket etter 12 mm kjøring. Start før null og fortsett forbi 240 mm. Sjekk enden med linjal. Like steder slås sammen. Ved hopp over 4 mm, prøv langsommere mating. Med `"raa"` kan dere øve på simulerte opptak. Ingen programvariabler trengs.

Bruk `kilde = "egen"` for egne striper. Ved hull i signalet eller manglende bil, behold råfila og fortsett med `"sim"` i B1a.py.

**Første kjøring** · Kjør `python B1a.py` med `"raa"`. Sett `steg = 0` og kjør igjen. Prikkene viser målingene på stripa med smuss. Se etter steder der prikkene faller mens den stiplede kurven er høy.

## Uke 4 · Hva ser øyet?

Mål først det rene sporet og deretter sporet med smuss fra samme start. I [eksempeldataene](kode/sim_B1a.csv) er hjulvinklene allerede gjort om til mm. Bruk «Hvordan lager jeg et jevnt rutenett?» i Matematikkverksted. Tegn lys mot sted. Marker hvor én smal strek og to brede nabomerker vises. Sjekk at det finnes lyst papir på begge sider av merkene. Lagre de to kurvene og midtene til de brede merkene målt med linjal. Uten utstyr, bruk grensene for «Ren stripe» i utskriften. Kontroller dem mot øvingsarket.

## Uke 5 · Hvor mange treff?

1. Følg [varmemalen](varme.md). Regn ett steg for hånd på tre målepunkter ved en smal strek. Sammenlign steglengder ved lik diffusjonstid.
2. Et treff er en sammenhengende rekke verdier **under** terskelen. Utskriften viser første og siste punkt på samme linje. Hvis de er 14 og 30 mm, er midten $(14+30)/2=22$ mm. Én rad med like tall betyr ett enkelt målepunkt. Velg terskel mellom mørkt og lyst. Bytt `steg` i Python fra 0 til for eksempel 2, 8 og 32. Hva skjer ved de to nærmeste merkene?
3. Bruk ren stripe som referanse. Avtal en toleranse i mm ut fra hvor presist dere finner midten, mindre enn halve minste avstand mellom merkene. Koble det nærmeste ledige treffet innenfor toleransen til hvert merke fra venstre mot høyre. Bruk hvert treff og hvert merke bare én gang. Uten treff blir merket tapt. Uten merke er treffet falskt. Lagre en tabell med begge feiltall og begrunn valget av terskel og antall steg.

## Uke 6 · Nytt papir

Lås valgene. Skriv ned verdiene til `steg`, `terskel` og toleransen i mm. Bruk [nytt ark](ark/B1a-ny.pdf) og anslå hvilke merker dere vil skille. Skriv antall forventede tap og falske treff før dere tar nye målinger eller velger `kontroll = True` for [den nye serien](kode/sim_B1a_kontroll.csv). Bruk nå det rene sporet på **det nye arket** som referanse. Tell på samme måte. Lagre avvik i mm for treffparene og forskjellen fra begge forventede feiltall.

**Videre** · Doble avstanden mellom målepunktene. Hvordan må $Δτ$ endres for å beholde samme $r$? **Vis fram** kilde, kurver, valgt regel, anslag og kontrolltabell. **Til hver enkelt** · Kan riktig antall treff skjule to ulike feil?
