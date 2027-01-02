# Python og målinger

Hvert prosjekt har én side der alt skjer. Dere kan også laste ned hele prosjektet og jobbe på egen maskin. **Velg én av delene og hold dere til den.** Oppgavene og programmene er de samme.

[Oversikt](index.md) · [Velg prosjekt](valg.md) · [EV3 med Python](ev3.md) · [Notatark (PDF)](ark/Notat.pdf)

## På prosjektsiden

1. Åpne prosjektet fra [oversikten](index.md) og finn uka dere jobber med.
2. Klikk i koden og trykk **Shift + Enter**. Første gang kan det ta litt tid å hente Python.
3. Finn en verdi dere kan forklare for hverandre. Prøv så endringen i oppgaven og kjør på nytt. Hva forandret seg?

I [Robotens fart](robotens_fart.md#python-4) måler sensoren 259 mm til veggen i første øyeblikk. Hvorfor står det likevel null i utskriften for hvor langt hjulene har rullet?

**Spar kontrollen.** Bli enige om et tall med enhet eller et forventet utfall og skriv det ned. Først da setter dere `kontroll = True`.

### Egne målinger i nettleseren

Bruk for eksempel Chrome eller Edge på Windows. Slå på Bluetooth og synlighet på EV3, slå av iPhone/iPad-modus og par klossen i Bluetooth-innstillingene på maskinen.

Under **Egne målinger** på prosjektsiden åpner dere robotprogrammet i en ny fane med Brick Studio. Velg **Koble til EV3** og finn klossen i lista. Velg **Registrer data** og så **Kjør kode og registrer**. Programmet har allerede valgt riktige sensorer og riktig tid. Bruk programmet fra riktig prosjektside, særlig når dere deler skanner mellom to prosjekter. Når roboten er ferdig, åpner dere **Registrer data**, velger **Oppdater** og så **Send til prosjektet**. Gå tilbake til prosjektsiden for å se opptaket.

- Bruk samme nettleser på samme maskin hele veien. Opptakene lagres i denne nettleseren. Ta en kopi før dere rydder nettleserdata eller bytter maskin.
- Skal opptaket over på en annen maskin, velger dere **Lagre kopi** på den ene og **Hent en CSV-fil fra datamaskinen** på den andre. Behold navnet fra oppgaven, for eksempel `ark1.csv`. Fjern eventuelle tillegg som ` (1)` før import.
- Kjør cellen med egne målinger på nytt når dere har lukket siden og kommer tilbake.

## På egen maskin

Under **Kom i gang** på prosjektsiden velger dere **Last ned hele prosjektet**. Pakk ut hele ZIP-fila. Etter installasjonen trenger dere ikke nett.

| I mappa | Hva er det? |
| --- | --- |
| `kjorelengde.ipynb` | Oppgaven og koden samlet i en Jupyter-notatbok |
| `uke1.py`, `uke2.py` og videre | De samme programmene som vanlige Python-filer |
| `maalinger.py` | Her skriver dere inn egne mål når dere bruker Python-filene |
| `robot` | Programmet til EV3, som dere åpner i Brick Studio |
| `opptak` | Her legger dere CSV-filene fra Brick Studio |
| `verktoy` | Funksjonene som regner og tegner, og eksempelmålingene |

### Gjør Python klar én gang

1. Installer Python 3 og [VS Code](https://code.visualstudio.com/) med utvidelsene **Python** og **Jupyter** fra Microsoft.
2. Velg **Fil → Åpne mappe** og åpne mappa dere pakket ut.
3. Velg **Terminal → Ny terminal** og skriv

~~~sh
python -m pip install -r requirements.txt
~~~

### Kjør og endre

- **Notatbok.** Åpne `.ipynb`-fila. Velg Python 3 øverst til høyre og kjør en celle med **Shift + Enter**.
- **Python-filer.** Åpne fila for uka og velg **Run Python File**. Kommer det flere figurer, kan de ligge bak hverandre. Lukk dem før neste kjøring.

Endre verdien til høyre for likhetstegnet. Bruk punktum i desimaltall, for eksempel `0.25`.

### Egne målinger på egen maskin

Åpne programmet i mappa `robot` med **Åpne kode** i Brick Studio. Koble til EV3 [som i nettleseren](#egne-målinger-i-nettleseren). Velg **Registrer data** og så **Kjør kode og registrer**. Programmet har allerede valgt riktige sensorer og riktig tid. Når roboten er ferdig, åpner dere **Registrer data**, velger **Oppdater** og deretter navn og **Lagre CSV**. Legg fila i mappa `opptak`. Skriv målene i `maalinger.py` eller i den samme cellen i notatboka.

### Vil dere endre en figur?

Funksjonene ligger i `verktoy`. I Fjellkartlegging kan dere åpne `terreng.py`, finne `tegn_kart` og bytte `"o-"` med `"o--"`. Kjør uke 1 på nytt. Nå har begge stiene stiplede linjer. Bruker dere notatboka, må dere starte Python på nytt først.

## Les av sensorene rett på EV3 {#port-view}

Vil dere bare vite ett tall, for eksempel en fargekode, trenger dere verken program eller opptak.

1. Åpne **Port View** under **Brick Apps** på EV3. Skjermen viser hva hver port måler akkurat nå.
2. Gå til porten med piltastene.
3. Trykk på midtknappen og velg hva porten skal vise.

| Dere vil lese av | Velg i Port View |
| --- | --- |
| Reflektert lys i prosent | `COL-REFLECT` |
| Omgivelseslys i prosent | `COL-AMBIENT` |
| Fargekode | `COL-COLOR` |
| Hvor mange grader en motor har dreid | `L-MOTOR-DEG` eller `M-MOTOR-DEG` |
| Bryter | Viser 1 når den er inne, og 0 når den er ute |

Gå ut med **Tilbake** før dere starter robotprogrammet.

## Hva ligger i et opptak?

Et opptak er en tabell med én rad per måling. `elapsed_ms` er tiden i millisekunder. Del på 1000 for å få sekunder. Sensorene leses etter tur, og tiden mellom to rader kan variere litt.

| Kolonne | Hva står der? |
| --- | --- |
| `p4_range_mm` | Avstanden fra ultralydsensoren på port 4. 2550 mm betyr at ekkoet mangler. |
| `p3_light_pct`, `p3_ambient_pct` | Reflektert lys eller omgivelseslys på port 3, i prosent |
| `p3_color_id` | Fargekoden på port 3 |
| `p1_pressed` | 1 når bryteren på port 1 er trykket inn, ellers 0 |
| `B_deg`, `C_deg` | Motortellerne på B og C i grader |
| Navn som begynner med `v_` | En variabel i robotprogrammet, for eksempel `v_power_pct` |

**Et eksempel fra «Robotens fart».** Etter 600 ms viser sensoren 425 mm til veggen. De to hjultellerne viser 110° og 92°. De startet på 150° og 130°. Begge har altså gått ned, den ene med 40° og den andre med 38°. Med en hjulomkrets på 175 mm gir [hjulprøven](utstyr/bil.md) en forflytning på omtrent 19 mm. Hvilken verdi fra starten trenger dere for å finne forflytningen fra ultralyden?

## Hvis dere står fast

Les siste linje i feilmeldingen først. Med `egne=False` kan dere fortsette på samme oppgave med eksempelmålingene mens dere ordner opptaket.

| Det dere ser | Prøv dette |
| --- | --- |
| «Kjør cellen under Egne målinger først» | Gå til den cellen på prosjektsiden, kjør den og prøv igjen. |
| «Finner ikke opptaket» | Sammenlign navnet med navnene på opptakene. På egen maskin skal CSV-filene ligge i `opptak`. |
| Opptaket dukker ikke opp på prosjektsiden | Bruk samme nettleser som i Brick Studio og velg **Send til prosjektet** en gang til. |
| `python` er ukjent | Prøv `python3` eller `py`. |
| Python finner ikke NumPy eller Matplotlib | Kjør installasjonen over med samme Python som dere bruker til programmet. |
| Python finner ikke `verktoy` | Pakk ut hele ZIP-fila og åpne hele mappa. |
| Et punkt ser urimelig ut | Sjekk utstyret og enheten, og ta et nytt opptak. |

Se også «Jeg har måledata. Hvordan …?» i Matematikkverksted.
