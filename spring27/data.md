# Fra målefil til figur

[Start](index.md) · [Velg prosjekt](valg.md) · [Notatark](ark/Notat.pdf)

## Første kjøring på egen maskin

1. Last ned [prosjektene som ZIP](https://github.com/aacchhee/ev3-teaching/archive/refs/heads/spring27-dev.zip) og pakk ut. I VS Code velger dere **Fil → Åpne mappe** og finner `spring27/kode`. Behold programmene og CSV-filene i samme mappe. Lenken «Startprogram» i kapitlet viser koden på GitHub. Dere kjører kopien dere pakket ut.
2. Åpne fila med prosjektkoden, for eksempel `A1.py`. La `kilde = "sim"` og `kontroll = False` stå. Velg **Terminal → Ny terminal**. Skriv `python A1.py` og trykk Enter. Bytt A1 med deres egen kode, for eksempel `python B1a.py`. På noen maskiner heter kommandoen `python3` eller `py`.
3. Se etter **SIMULERTE DATA** og filnavnet i terminalen. I A–C åpnes også figurer. Se bak det første vinduet hvis dere savner en figur. I D begynner dere med en tabell. Finn igjen én rad fra CSV-fila. **Lagre** figuren med diskettknappen før dere lukker alle figurvinduene.
4. Prøv endringen i kapitlet. Endre bare verdien til høyre for likhetstegnet. Behold anførselstegn rundt tekst. Skriv desimaltall med punktum i Python, for eksempel `0.25`. Lagre med **Ctrl+S** eller **⌘S**. I terminalen gjentar dere siste kommando med pil opp og Enter. Ta vare på kopier med navn som `A1_uke1.py` og merk figurer med forsøk og kilde.

**Vent med kontrollen.** Filene med `_kontroll` inneholder nye eller skjulte observasjoner. Skriv ned et tall med enhet eller et forventet utfall før dere bytter til `kontroll = True`. Sett tilbake til `False` når dere skal jobbe med den første serien igjen. Ikke bruk kontrollfila til å velge modellen.

## Hvis dere står fast

| Det dere ser | Prøv dette |
| --- | --- |
| `python` er ukjent | Prøv `python3` eller `py`. Mangler Python 3, bruk nettleseren nedenfor. |
| `No module named 'numpy'` eller `'matplotlib'` | Med nett, kjør `python -m pip install numpy matplotlib` i terminalen. Bruk samme Python-kommando som når dere kjører programmet. |
| `can't open file` eller `No module named 'les'` | Åpne den utpakkede **kode**-mappa. Se etter både prosjektfila og `les.py`. B1a og B1b trenger også `varme.py`. |
| Manglende CSV eller `KeyError` | Les siste feillinje. Sjekk filnavn, store og små bokstaver, skilletegn og kolonnenavn mot eksemplet. |
| Ingen endring i figuren | Sjekk at dere lagret samme fil som dere kjører, og lukk det gamle vinduet. |

## I emnets nettleser

Bruk Matematikkverksted → «Jeg har måledata. Hvordan …?» → «Hvordan leser jeg en CSV-fil?». Velg et kodevindu med **Filer**.

1. Velg **Åpne filer**. Last opp alle CSV-filene som starter med `sim_` og prosjektkoden deres, for eksempel `sim_A1.csv`, `sim_A1_skala.csv` og `sim_A1_kontroll.csv`. Bruk de opprinnelige navnene. Koden leser kontrollfila først når dere ber om det.
2. Tøm eksempelkoden. Lim inn hele [les.py](kode/les.py). For B1a og B1b, lim inn [varme.py](kode/varme.py) på neste linje. Lim så inn startprogrammet under, **i samme vindu**. Fjern linjene som begynner med `from les import` og `from varme import`.
3. Kjør med **Shift + Enter**. Endre innstillingene i prosjektdelen og kjør alt igjen. Kopier arbeidet til en egen fil før dere går. Ved nye filnavn som `sim_A1-2.csv`, sjekk hvilken kopi programmet leser. Hvis filvalget mangler, bruk lokal Python.

## Egne målinger og reserve

Mål selv når utstyret er tilgjengelig og godkjent. Opprett en egen mappe utenfor kode for råfiler. Behold også avbrutte forsøk, og merk dem. **Aldri overskriv en råfil.** Bruk eksempelfilene som mal for nye, tomme tabeller. Ta bare med overskriften. Bytt forstavelsen `sim_` i filnavnet til `egen_` og skriv `egen` i kildekolonnen på hver rad. Lagre prosjektfilene i `kode` eller last dem opp i samme kodevindu. Sett `kilde = "egen"` i programmet.

| Felt | Slik fyller dere det ut |
| --- | --- |
| `kilde` | `egen` for målinger, `sim` for simulerte data |
| `forsok` | Bruk forsøksnavnene i eksemplet, f.eks. `sveip1` og `sveip2`. Før koblingen til råfilene i notatet. |
| `tid_s` | Sekunder fra forsøksstart, eventuelt tidspunktet for siste avlesning i en oppsummering |
| Øvrige felt | Følg overskriften. `pct` betyr prosent, `grad` betyr grader. Bruk tekstformat for bitstrenger med null først. |

Lagre som UTF-8 med semikolon og desimalkomma eller desimalpunkt. For eksempel kan en linje i en egen B1a-fil være `egen;ren;0,25;20;73`. Avstand i mm og lys i prosent må være gyldige før dere går videre. Skriv `nan` for et manglende tall og `ukjent` for uavklart farge eller last. Tomt lasterom har en egen kode. Leseren stopper ved manglende tall. Undersøk hullet og mål om igjen, velg et komplett forsøk eller gå over til simulering **ved samme oppgave**. Hold kildene i separate kjøringer. Oppgi hvilke kontroller som fortsatt mangler på utstyret.

## Fra EV3 til tabellen

Bruk bare frigitt utstyr med tilhørende godkjent program. Målestasjonen må ha riktig feste, bevegelsesgrenser og stoppfunksjon. Mangler dette, bruk datafilene. En skisse viser måleprinsippet og kan ikke erstatte en byggeveiledning.

1. Følg [Målinger fra Brick Studio](https://github.com/aacchhee/ev3-teaching/blob/spring27-dev/spring27/maalinger/README.md) (lokalt i `maalinger/README.md`). Finn prosjektet i kanaltabellen. Sjekk portene og prøv et kjent mål før opptak. Ved fare, stopp straks.
2. Sjekk filnavn, første og siste rad, hull og gjentatte verdier. Har dere tilgang til «Fra EV3 til graf» med CTMs filvelger, kan dere undersøke originalfila der. Denne ekstrasiden krever emnets utvidelse. Dere kan også lese fila som tekst uten nett.
3. Åpne **en kopi** som kommaseparert tekst. Lag prosjekttabellen med semikolon. Del `elapsed_ms` på 1000. Dette er slutten av hver avlesningsrunde. Kanalene leses etter tur. Første rad kommer før programstart. Noter pådrag, planlagt varighet, faktisk stoppmåte, nullmerke og målebånd separat. Motorens rapporterte fart i prosent kan ikke gi pådraget.

| Valg | Eksempel på råfelt | Før videre |
| --- | --- | --- |
| distance | `p4_range_mm` | mm, undersøk 2550 som mulig manglende ekko |
| reflection / ambient | `p3_light_pct` / `p3_ambient_pct` | reflektert lys / omgivelseslys i % |
| degrees | `B_deg`, `C_deg` | trekk fra første verdi før omregning |
| color / touch | `p3_color_id` / `p1_pressed` | oversett farge etter egen prøve, bryter 0 eller 1 |

**Eksempel for B1b.** Ved 600 ms viser råfila 425 mm og motorvinklene 110° og 92°. Hvis startvinklene var 150° og 130°, er endringene −40° og −38°. Med målt omkrets 175 mm blir raden i prosjektfila `egen;tur1;0,6;425;-40;-38;175`. I A3 fører dere i stedet én rad per avsluttet tur.

[Brick Studio · Record measurements](https://github.com/aacchhee/brickstudio/blob/main/classroom/README.md#record-measurements) · [EV3 · Recording](https://github.com/aacchhee/ev3-libs/blob/main/CAPTURE.md). Sjekk på selve enheten at opptak, kanalvalg, tidsoppløsning og eksport fungerer. Ingen automatisk omforming til prosjektfilene er forutsatt.
