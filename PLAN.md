# IMAG2024 våren 2027 · prosjektplan

Her samler vi nye prosjektideer på grenen `spring27-dev`. [Versjon 1](g2024/IMAG2024.md) og [versjon 2](g2024-v2/README.md) ligger uendret som referanser.

## Forslag til semester

| Uker | Tema |
| --- | --- |
| 1–3 | Flervariabelanalyse |
| 4–6 | Stasjonære partielle differensialligninger og varmeledning |
| 7–9 | Transport og bølger |
| 10–12 | Diskret matematikk med logikk og grafer |

Målet er to eller tre valgmuligheter per tema. Hvert prosjekt skal ha en illustrert byggeveiledning og en aktivitet hver uke. Først bygger gruppa og prøver måleutstyret. Så samler den data og regner på dem. Til slutt prøver den en forutsigelse og viser hva som skjedde. Grupper som deler utstyr, kan veksle mellom forsøk og analyse i puljer på to eller tre grupper.

Forprosjektet er en øvelse i muntlig presentasjon. Ved muntlig eksamen presenterer hver student to prosjekter.

## Flervariabelanalyse · A2 lysfølger

**A2.1 er valgt for første utprøving.** Vi har foreløpig en plan. Byggetid, bevegelsesområde og målekvalitet gjenstår å prøve med utstyret.

Kan en robot finne ut hvilken vei den bør snu seg for å få mer lys? En fast bordlampe spiller rollen som sola. EV3 måler relativ lysstyrke med fargesensoren i modus for omgivelseslys. Et solcellepanel og energisettet trengs ikke. Målingene sier ingenting direkte om elektrisk effekt.

### A2.1 · Én sensor, to motorer

Bygg et lite stativ som kan svinge mot høyre og venstre og vippe opp og ned. Plasser sensoren nær skjæringspunktet mellom aksene. Da endres avstanden til lampa lite når sensoren snur seg. La EV3-klossen stå i ro og gi ledningene nok slakk i begge ytterstillinger.

| Uke | Hva gruppa gjør | Hva gruppa tar med videre |
| --- | --- | --- |
| 1 | Bygg etter bilder, velg nullstilling og la roboten sveipe langs én akse to ganger. | To kurver som viser hvor godt målingen kan gjentas. |
| 2 | La roboten skanne for eksempel 9 × 7 retninger. Stans i hver retning og logg begge vinklene og lysnivået. | En måletabell, en flate og et nivåkurvekart for $I(α, β)$, der α er svingvinkelen og β er helningsvinkelen. |
| 3 | Velg et indre punkt med en tydelig helning. Anslå de to partiellderiverte fra nabomålingene. Bruk gradienten til å foreslå en liten bevegelse. | En forutsigelse og en ny måling før og etter at roboten utfører bevegelsen. Sammenlign endringen med variasjonen fra uke 1. |

Bruk grader for begge aksene og regn om motorvinklene hvis det er tannhjulsutveksling. Ett begrunnet retningsvalg er nok. Roboten skal utføre hele skanningen selv.

### Første prøve og byggeveiledning

1. **Prøv lyset først.** La én motor dreie sensoren forbi en fast lampe i vanlig romlys. Gjenta sveipet fra begge sider. Flytt lampa og se om toppen følger med. Hvis målingene ligger på maks eller kurven er nesten flat, prøv en annen avstand eller et kort rør av svart papir. Gå videre når toppområdet er synlig og endringen mellom retninger er større enn variasjonen ved gjentakelse.
2. **Bygg kort og stabilt.** Sikt mot ett EV3 Education-sett 45544, to motorer, én fargesensor, omtrent 80–120 deler og under 45 minutter byggetid. Lån deler fra et ekstra 45544 ved behov og oppgi dem i delelista. Foreløpige mål er ±60° sving og ±40° vipping. Sjekk klaring og kabelstrekk før grensene fastsettes.
3. **Bruk modellbiblioteket.** Undersøk dreiefoten og løfteleddet i [Robot Arm H25](https://github.com/aacchhee/ev3-models/tree/main/robots/robot-arm). Prøv direkte drift for vipping hvis det gir et enklere feste. Bruk et eksisterende sensorfeste der det passer. Lag en redigerbar [byggeplan med trinn](https://github.com/aacchhee/ev3-models/blob/main/STEP-PLANS.md) og tegn modellen med bibliotekets LDraw-verktøy.
4. **Prøv veiledningen.** Bruk [kontrollverktøyene](https://github.com/aacchhee/ev3-models/tree/main/tools/routine-check) for forbindelser, kollisjoner, monteringsrekkefølge og antall deler. La deretter en ny gruppe bygge etter bildene og gjenta skanningen med begge aksene. Kontroller slark, nullstilling og at en flyttet lampe gir en tilsvarende forskyvning på kartet.

### To andre utforminger

- **A2.2 · Fire sensorer rundt et skyggekors.** Sammenlign lysnivåene på høyre og venstre side og oppe og nede. Kan roboten følge en lampe i bevegelse? Sammenlign retningen fra disse forskjellene med gradienten fra en skanning. De fire sensorene må kalibreres mot hverandre og opptar alle inngangene. Sjekk støtte for NXT-lyssensorene før denne varianten velges.
- **A2.3 · Ombygd H25.** Behold fargesensoren som finner løfteleddets nullstilling. Lån en ekstra fargesensor og fest den på en bjelke som vipper med leddet, nær dreieaksen. Undersøk hvor mye avstand og retning endres under bevegelsen. Denne varianten kan brukes til en tidlig måleprøve hvis en H25 allerede er bygd.

[Laboratorieoppgaven fra Politecnico di Milano](https://colombo.faculty.polimi.it/EV3/LabSessions.pdf) viser prinsippet med én akse og en lyssensor som modell for et solcellepanel.
