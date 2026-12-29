# Fra målefil til figur

[Start](index.md) · [Velg prosjekt](valg.md) · [Notatark](ark/Notat.pdf)

## Kjør det første eksemplet

1. Last ned [grenen som ZIP](https://github.com/aacchhee/ev3-teaching/archive/refs/heads/spring27-dev.zip), pakk ut og åpne mappa `spring27/kode` i VS Code. Behold filene samlet. Bruk Python 3 med NumPy og Matplotlib. Hvis de mangler, kan dere installere dem med `python -m pip install numpy matplotlib` mens dere har nett.
2. Åpne terminalen i **kode**. Kjør `python A1.py` for A1, eller bytt ut A1 med prosjektkoden deres. På noen maskiner heter kommandoen `python3`. Lukk figurvinduet for å komme videre. Ingen av programmene styrer en robot.
3. Finn filnavnet og kilden i utskriften. Sjekk én rad mot figuren eller tabellen. Lagre en kopi av programmet. Endre én ting, lagre og kjør igjen. Gi figuren et navn med forsøk og kilde når dere lagrer den.
4. Skriv ned anslaget før dere setter `kontroll = True`. Da først leser programmet fila med `_kontroll`. Legg bort kontrollmålingene også når dere lager egne filer.

**I emnets nettleser** kan dere bruke Matematikkverksted → «Jeg har måledata. Hvordan …?» → «Hvordan leser jeg en CSV-fil?». I et vindu med **Filer**, velg **Åpne filer** og hent prosjektets CSV-filer fra mappa `kode`. Tøm eksempelkoden. Lim inn [les.py](kode/les.py), deretter [varme.py](kode/varme.py) for B1a og B1b, så startprogrammet. Utelat linjene som begynner med `from les import` og `from varme import`. Kjør alt med **Shift + Enter**. Kopier koden tilbake til en egen fil og last ned data før dere går. Sjekk eventuelle nye filnavn ved gjentatt opplasting. Bruk lokal Python hvis filvalget mangler.

## Egne målinger og reserve

Mål selv når utstyret er tilgjengelig og godkjent. Opprett en egen mappe utenfor kode for råfiler. Behold også avbrutte forsøk, og merk dem. **Aldri overskriv en råfil.** Bruk eksempelfilene som mal for nye, tomme tabeller. Ta bare med overskriften. Bytt forstavelsen `sim_` i filnavnet til `egen_` og skriv `egen` i kildekolonnen på hver rad. Sett `kilde = "egen"` i programmet.

| Felt | Slik fyller dere det ut |
| --- | --- |
| `kilde` | `egen` for målinger, `sim` for simulerte data |
| `forsok` | Bruk gruppenavnene i eksemplet, f.eks. `sveip1` og `sveip2`. Før koblingen til råfilene i notatet. |
| `tid_s` | Sekunder fra forsøksstart, eventuelt tidspunktet for siste avlesning i en oppsummering |
| Øvrige felt | Følg overskriften. `pct` betyr prosent, `grad` betyr grader. Bruk tekstformat for bitstrenger med null først. |

Lagre som UTF-8 med semikolon og desimalkomma eller desimalpunkt. For eksempel kan en linje i en egen B1a-fil være `egen;ren;0,25;20;73`. Avstand i mm og lys i prosent må være gyldige før dere går videre. Skriv `nan` for et manglende tall og `ukjent` for uavklart farge eller last. Tomt lasterom har en egen kode. Leseren stopper ved manglende tall. Undersøk hullet og mål om igjen, velg et komplett forsøk eller gå over til simulering **ved samme oppgave**. Hold kildene i separate kjøringer. Oppgi hvilke kontroller som fortsatt mangler på utstyret.

## Fra EV3 til tabellen

Bruk bare frigitt utstyr med tilhørende godkjent program. Målestasjonen må ha riktig feste, bevegelsesgrenser og stoppfunksjon. Mangler dette, bruk datafilene. En skisse viser måleprinsippet og kan ikke erstatte en byggeveiledning.

1. Sjekk portene mot veiledningen. Velg **Record data** i robotmenyen i Brick Studio. Velg kanaler, intervall og tidsgrense. Bruk én modus per sensor, den samme som i programmet. **Record only** gir en passiv prøve. Se etter riktig endring ved et kjent mål.
2. Bruk **Run code and record** bare ved klarert forsøk. Opptaket slutter når programmet eller tidsgrensen er nådd. Ved fare, stopp straks. Et avbrudd kan gi en ufullstendig fil.
3. Etter fullført forsøk, velg **Record data → Refresh → Save CSV**. Sjekk filnavn, første og siste rad, hull og gjentatte verdier. Ved overføringsfeil, koble til igjen og prøv å hente den samme fila.
4. Åpne **en kopi** som kommaseparert tekst. Lag prosjekttabellen med semikolon. Del `elapsed_ms` på 1000. Dette er slutten av hver avlesningsrunde. Kanalene leses etter tur. Første rad kommer før programstart. Noter pådrag, planlagt varighet, faktisk stoppmåte, nullmerke og målebånd separat. Motorens rapporterte fart i prosent kan ikke gi pådraget.

| Valg | Eksempel på råfelt | Før videre |
| --- | --- | --- |
| distance | `p4_range_mm` | mm, undersøk 2550 som mulig manglende ekko |
| reflection / ambient | `p3_light_pct` / `p3_ambient_pct` | reflektert lys / omgivelseslys i % |
| degrees | `B_deg`, `C_deg` | trekk fra første verdi før omregning |
| color / touch | `p3_color_id` / `p1_pressed` | oversett farge etter egen prøve, bryter 0 eller 1 |

**Eksempel for B1b.** Ved 600 ms viser råfila 425 mm og motorvinklene 110° og 92°. Hvis startvinklene var 150° og 130°, er endringene −40° og −38°. Med målt omkrets 175 mm blir raden i prosjektfila `egen;tur1;0,6;425;-40;-38;175`. I A3 fører dere i stedet én rad per avsluttet tur.

[Brick Studio · Record measurements](https://github.com/aacchhee/brickstudio/blob/main/classroom/README.md#record-measurements) · [EV3 · Recording](https://github.com/aacchhee/ev3-libs/blob/main/CAPTURE.md). Sjekk på selve enheten at opptak, kanalvalg, tidsoppløsning og eksport fungerer. Ingen automatisk omforming til prosjektfilene er forutsatt.
