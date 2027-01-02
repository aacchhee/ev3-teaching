# Fra målefil til figur

Hvordan vet dere at en kurve viser det dere målte? Begynn med én rad i en fil. Finn igjen tidspunktet, stedet eller forsøket i utskriften, og se hva som har skjedd med tallet på veien.

[EV3 med Python](ev3.md) · [Velg prosjekt](valg.md) · [Notatark (PDF)](ark/Notat.pdf) · [Alle startprogrammer](index.md)

## Prøv et forsøk i nettleseren

Åpne prosjektet fra [oversikten](index.md) og finn uka dere jobber med. Kodevinduet står sammen med oppgaven. **Kjør** på oversikten tar dere rett til første kodevindu. Hvert kodevindu kan kjøres for seg. Skriv inn egne valg på nytt når dere går videre til et nytt vindu. Har dere allerede lastet ned prosjektet, kan dere følge [oppskriften for egen maskin](#python-på-egen-maskin).

1. Klikk i koden og trykk **Shift + Enter**. Første gang kan det ta litt tid å hente Python.
2. Se etter **SIMULERT OPPTAK** eller **SIMULERTE DATA** og et filnavn. Noen forsøk gir en tabell, andre viser også figurer.
3. Finn en verdi dere kan forklare for hverandre. Prøv så endringen i oppgaven og kjør på nytt. Hva forandret seg?

I [Robotens fart](robotens_fart.md#python-4) kan dere for eksempel lete etter den første avstanden i [målefila](kode/raadata/sim_robotens_fart_1.csv). Avstanden til veggen er positiv fra første øyeblikk. Hvorfor står det likevel null i utskriften for hvor langt hjulene har rullet?

### Velg datakilde

Se etter linjen med `kilde` øverst i programmet. I papirøvelser uten målefiler trenger dere ingen datakilde. Endre bare teksten mellom anførselstegnene.

| Hva skal dere gjøre? | Valg i koden |
| --- | --- |
| Prøve forsøket med simulerte opptak og notater | `kilde = "raa"` |
| Bruke egne opptak eller videoobservasjoner | `kilde = "egen"` |
| Fortsette med ferdige tabeller hvis en måling eller måleleseren mangler | `kilde = "sim"` |

De ferdige tabellene har semikolon mellom feltene. Opptakene fra EV3 har komma. Programmet leser begge i sitt opprinnelige format. La skilletegnene stå.

**Spar kontrollen.** Bli enige om et tall med enhet eller et forventet utfall og skriv det ned. Først da åpner dere kontrollfila eller setter `kontroll = True`. Sett verdien tilbake til `False` når dere vil arbeide med den første serien igjen.

### Bruk deres egen fil

Bruk [Brick Studio](https://aacchhee.github.io/brickstudio/) til å [registrere målinger fra EV3](#fra-ev3-til-målefil) og lagre dem som CSV. Har dere allerede en fil, kan dere gå rett til kodevinduet i oppgaven.

Åpne **Filer → Åpne filer** i kodevinduet. Velg én eller flere CSV-filer. Når listen viser filene, kan Python lese dem.

- Skriv filnavnet slik det står i listen, også hvis dere har valgt samme fil flere ganger. Se **Egne målinger** under kodevinduene for å finne argumentene som hører til uka.
- Fyll inn målene fra forsøksnotatene og velg `kilde = "egen"`. Oppgaven viser hvor dere skal skrive inn hvert mål.
- Kjør på nytt. Sjekk at filnavn og forsøk stemmer med det dere vil undersøke.

**Lagre før dere forlater siden.** Kopiene i nettleseren er midlertidige. Etter omstart av Python eller ny innlasting må dere velge filene igjen.

## Fra bygg til målefil

For transportbåndet må dere laste ned `C1_kurs.py` fra tabellen. For de andre EV3-opptakene finner dere programmet under **Modellfiler** i Brick Studio eller via **Download raw file** på GitHub. Velg **Åpne kode** i Brick Studio. Velg **Registrer data → Kjør kode og registrer**. Bruk innstillingene i utstyrslenken for prosjektet.

| Utstyr | Program | Ta vare på |
| --- | --- | --- |
| [Papirskanner](utstyr/skanner.md) | [A1_B2.py](https://github.com/aacchhee/ev3-models/blob/main/robots/paper-scanner/A1_B2.py) | Ett kart og to skanninger av samme bilde. Finn nullpunkt i hver fil. |
| [Lysfølger](utstyr/dreiefot.md) | [A2.py](https://github.com/aacchhee/ev3-models/blob/main/robots/light-follower/A2.py) | To sveip, ett nett og ett kontrollsteg. |
| [Transportbånd](utstyr/skanner.md) | [C1_kurs.py](kode/C1_kurs.py) | A ved 10 og B ved 20. Begge lysspor i hver fil. |
| [Bølgemaskin](utstyr/bolge.md) | Håndhjul og video. La motoren stå uten kabel. | Puls med retur og stående bølge med ti hele runder. Ingen CSV kreves. |
| [Sorteringskarusell](utstyr/dreiefot.md) | [D1.py](https://github.com/aacchhee/ev3-models/blob/main/robots/sorting-carousel/D1.py) | Filene og de observerte plassene i hver runde og rute. |
| [Ferje](utstyr/ferje.md) | [D3.py](https://github.com/aacchhee/ev3-models/blob/main/robots/farmers-ferry/D3.py) | Én fil per forsøk med last eller avvisning, og én fil for seks tomme rundturer. |

Velg **Oppdater → Lagre CSV** etter hver kjøring. Åpne originalene i kodevinduet for uka. En omdøpt kopi teller fortsatt som samme forsøk.

## Vil dere endre en figur?

Velg **Jupyter-notatbok** øverst i [prosjektet](index.md). Notatboka inneholder både eksempeldataene, én kodecelle for hver uke og funksjonene som tegner figurene.

1. Åpne `.ipynb`-fila i JupyterLab eller i VS Code med Jupyter-utvidelsen. Velg en Python-kjerne med NumPy og Matplotlib og trykk **Kjør alle**.
2. Under **Forsøket** velger dere cellen for uka deres. Notatboka starter med `kilde = "sim"`. Installer måleleseren som beskrevet nedenfor hvis dere vil bruke opptak.
3. Gå til **Prosjektfunksjoner** hvis dere vil endre selve tegningen. I [Fjellkartlegging](fjellkartlegging.md#opptak) kan dere finne `tegn_kart` og bytte `"o-"` med `"o--"`. Kjør cellen med funksjonen og deretter forsøket. Nå har begge stiene stiplede linjer.

Lagre notatboka under et eget navn for å ta vare på endringene.

## Python på egen maskin

Med en lokal kopi kan dere lagre egne versjoner av programmet og fortsette uten nett etter installasjonen.

### Hent prosjektmappa

Åpne [prosjektene på GitHub](https://github.com/aacchhee/ev3-teaching/tree/spring27-dev), velg **Code → Download ZIP** og pakk ut. Hvis dere bruker Git, kan dere hente samme versjon i terminalen.

~~~sh
git clone --branch spring27-dev --single-branch https://github.com/aacchhee/ev3-teaching.git
~~~

I VS Code velger dere **Fil → Åpne mappe** og åpner `spring27/kode`. Behold hele mappa, også `raadata`. Startprogrammet i kapitlet bruker flere av filene i denne mappa.

### Gjør Python klar én gang

1. Installer Python 3, for eksempel 3.12, og utvidelsen **Python** fra Microsoft i VS Code.
2. Åpne kommandopaletten med **Ctrl+Shift+P** eller **⌘⇧P**. Velg **Python: Select Interpreter** og finn Python 3.
3. Velg **Terminal → Ny terminal**. Sjekk at dere står i `kode`. Med [Git](https://git-scm.com/downloads) installert og tilgang til nettet kan dere nå hente NumPy, Matplotlib og måleleseren fra CTM.

~~~sh
python -m pip install -r requirements.txt
~~~

<details>
<summary>Installasjon uten Git</summary>

Last ned [måleleseren som ZIP](https://github.com/Erasmus-CTM/ctm-libs/archive/2330f5c63bcf9867701567a44ee05a9f33e2e702.zip). Pakk ut og åpne en terminal i mappa som inneholder `pyproject.toml`. Bruk samme Python som i VS Code.

~~~sh
python -m pip install . matplotlib
~~~

Gå tilbake til `kode`. Hvis dere bare har NumPy og Matplotlib, kan dere arbeide med `kilde = "sim"`.

</details>

### Kjør og endre programmet

Åpne prosjektfila, for eksempel `fjellkartlegging.py`. Behold de opprinnelige innstillingene første gang. Velg **Run Python File** eller skriv kommandoen i terminalen.

~~~sh
python fjellkartlegging.py
~~~

Bruk filnavnet som står i oppgaven deres. Hvis det kommer flere figurer, kan de ligge bak hverandre. Lagre dem med diskettknappen og lukk vinduene før neste kjøring.

Endre verdien til høyre for likhetstegnet. Bruk punktum i desimaltall, for eksempel `0.25`. Lagre med **Ctrl+S** eller **⌘S** og kjør igjen. I terminalen kan dere hente forrige kommando med pil opp. Ta vare på en kopi for hver uke, for eksempel `fjellkartlegging_uke1.py`.

<details>
<summary>Hvor skal CSV-fila ligge på maskinen?</summary>

Et kort filnavn regnes fra mappa `kode`, også når terminalen står et annet sted. For en fil i undermappa «mine målinger» kan dere skrive

~~~python
resultat = vis_fart(kilde, fra_s, til_s, tur1=r"mine målinger/tur 1.csv", omkrets_mm=176)
~~~

En full sti virker også. På Windows kan den se ut som `r"C:\Forsøk\tur 1.csv"` og på Mac som `r"/Users/ola/Downloads/tur 1.csv"`. I nettleseren bruker dere bare navnet i fillisten.

</details>

## Fra EV3 til målefil

Hvor langt kan roboten bevege seg, og hva får den til å stoppe? Sjekk at banen er fri og at stoppfunksjonen virker før dere begynner.

### Før opptaket

Sammenlign portene med skissen i oppgaven og prøv et kjent mål. Hvis dere for eksempel flytter en bil 100 mm bort fra veggen, hvor mye skal avstanden øke?

I [Brick Studio](https://aacchhee.github.io/brickstudio/) velger dere **Registrer data**. Kryss av for kanalene i kapitlet. Velg samme sensormodus som i programmet.

| Valg | Når passer det? |
| --- | --- |
| **Bare registrer** | Dere vil lese av sensorene uten å kjøre et program på roboten. |
| **Kjør kode og registrer** | Dere vil se hva sensorene måler mens programmet kjører. Tidsgrensen avslutter også programmet. |

### Etter opptaket

1. Vent til EV3 er ferdig. Velg **Oppdater → Lagre CSV** én gang per forsøk. Behold navnet dere fikk. Unngå å lagre originalfila fra et regneark.
2. Hvis forbindelsen ble brutt, kobler dere til igjen og henter ferdige opptak. Merk avbrutte forsøk separat. En lesbar fil kan mangle slutten av forsøket.
3. Velg én måling og sammenlign den med en fysisk referanse. Ta vare på innstillingene i notatene. Farten motoren målte, forteller dere ikke hvilket pådrag programmet ba om.

### Hva betyr en rad?

`elapsed_ms` er tiden i millisekunder ved slutten av en avlesningsrunde. Del på 1000 for å få sekunder. Sensorene leses etter tur. Første rad kan komme før programstart, og tiden mellom to rader kan avvike fra intervallet dere valgte.

| Valg i opptaket | Felt i CSV-fila | Hva bør dere sjekke? |
| --- | --- | --- |
| distance | `p4_range_mm` | 2550 mm kan bety at ekkoet mangler. |
| reflection / ambient | `p3_light_pct` / `p3_ambient_pct` | Er det reflektert lys eller omgivelseslys i prosent? |
| degrees | `B_deg`, `C_deg` | Finn endringen fra startverdien eller det avtalte nullpunktet. |
| color / touch | `p3_color_id` / `p1_pressed` | Prøv fargene selv. En bryter gir 0 eller 1. |

**Eksempel fra «Robotens fart».** Etter 600 ms viser sensoren 425 mm til veggen. De to hjultellerne viser 110° og 92°. De startet på 150° og 130°. Begge tellerne har altså gått ned, den ene med 40° og den andre med 38°.

Med en hjulomkrets på 175 mm gir [hjulprøven](utstyr/bil.md) en forflytning på omtrent 19 mm etter 0,6 s. Hvilken verdi fra starten trenger dere for å finne forflytningen ut fra ultralyden? I «Kjørelengde» oppsummerer dere en hel tur i én rad.

<details>
<summary>Opptak med programvariabler og hendelser</summary>

Følg kanalvalget på utstyrssiden før dere starter. Flere prosjekter krever programvariabler for å kontrollere at forsøket er fullført. CTMs måleleser (`ctm_data`) kan også lese programvariabler og hendelser. Hva dere kan ta opp, avhenger av versjonen av Brick Studio og programmet på stasjonen.

Et tomt felt betyr at verdien er ukjent. Tallet 0 kan være en gyldig måling. Et hendelsesmerke har tid og tilstand, men ingen sensorverdier. Behold rekkefølgen mellom merker med samme tid og se etter en entydig avlesning i nærheten.

Sjekk navn og betydning i stasjonsprogrammet før dere bruker disse eksemplene.

| Prosjekt | Eksempler på felt og hendelser |
| --- | --- |
| Fjellkartlegging, Bilderekonstruksjon | `v_row` og `v_col` er rad og fysisk kolonne 0–10. `v_ready` er 1 når vogna står klar og 2 ved fullført skanning. |
| Kjørelengde | `v_power_pct` og `v_duration_s` er avtalt pådrag og planlagt tid. Behold målebånd og stoppmåte separat. |
| Merker og smuss, Robotens fart | Ingen nødvendige tilleggsfelt. Behold egne mål for hjul og startmerke. |
| Lysfølger | Ta med `v_ferdig`. `v_ready` er 1 i ro. Kontroller retning mot vinkelplanen. |
| Transportbånd | Velg reflektert lys på 3 og 4, grader på C og variablene `fart`, `vei` og `godkjent`. Sjekk `v_fart` (10 eller 20), `v_vei` for målevinduene og `v_godkjent = 1` på begge de siste radene. |
| Bølger | Bruk video. Et merke i et program kan ikke bekrefte tidspunktet i en video. |
| Sorteringskarusell | Ta med `v_ready` og `v_ferdig`. `v_place` er plassen ved stopp. Kode 1 er stopp, 2 godkjent og 3 avvist. |
| Ferje | `v_b`, `v_u`, `v_g`, `v_k` er de fire bitene før hendelsen. For `v_cargo` betyr 0 tom, 1 ulv, 2 geit, 3 kål og 4 ukjent. Se [hendelsene i Ferje](ferje.md). |

Se også [Brick Studio om opptak](https://github.com/aacchhee/brickstudio/blob/main/classroom/README.md#record-measurements) og [beskrivelsen av CSV-formatet](https://github.com/aacchhee/ev3-libs/blob/main/CAPTURE.md). Sjekk på enheten at opptak, kanalvalg, tidsoppløsning og eksport virker.

</details>

## Hvis dere står fast

Les siste linje i feilmeldingen først. Ta vare på originalen selv om dere må gjøre et nytt forsøk. Med simulerte data kan dere fortsette på samme oppgave mens dere venter. Merk resultatene med kilde.

| Det dere ser | Prøv dette |
| --- | --- |
| `python` er ukjent | Prøv `python3` eller `py`. Dere kan også bruke nettleseren. |
| Python finner ikke NumPy eller Matplotlib | Kjør `python -m pip install numpy matplotlib` med samme Python som dere bruker til programmet. |
| Python finner ikke startprogrammet eller `les` | Åpne hele mappa `kode`. «Merker og smuss» og «Robotens fart» trenger også `varme.py`. |
| Måleleseren mangler i nettleseren | Installer pakkene lokalt eller velg `kilde = "sim"`. |
| Manglende CSV eller `KeyError` | Sjekk filnavn, store og små bokstaver, skilletegn og kolonnenavn mot eksemplet. |
| Figuren er uendret | Sjekk filnavnet i utskriften. Lagre programmet, lukk gamle figurer og kjør igjen. |
| Et punkt ser urimelig ut | Kontroller enheter, sensormodus, fortegn, tidshull og gjentatte verdier. |

Se også «Jeg har måledata. Hvordan …?» i Matematikkverksted.
