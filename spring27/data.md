# Fra målefil til figur

[Start](index.md) · [Velg prosjekt](valg.md) · [Notatark](ark/Notat.pdf)

## Første kjøring på egen maskin

1. Hent [prosjektene](https://github.com/aacchhee/ev3-teaching/tree/spring27-dev) med `git clone --branch spring27-dev --single-branch https://github.com/aacchhee/ev3-teaching.git` eller bruk **Code → Download ZIP** og pakk ut. I VS Code velger dere **Fil → Åpne mappe** og finner `spring27/kode`. Behold hele mappa, også undermappa `raadata`. Lenken «Startprogram» i kapitlet viser koden på GitHub. Dere kjører kopien dere pakket ut.
2. Installer Python 3 (for eksempel 3.12) og utvidelsen Python fra Microsoft i VS Code. Åpne kommandopaletten med **Ctrl+Shift+P** (Mac **⌘⇧P**), velg **Python: Select Interpreter** og velg Python 3. Åpne en ny terminal i VS Code og sjekk at den står i `kode`. Med [Git](https://git-scm.com/downloads) installert, kjør `python -m pip install -r requirements.txt` én gang med nett. Dette installerer NumPy, Matplotlib og måleleseren fra CTM. Nå kan dere arbeide uten nett. Har dere bare NumPy og Matplotlib, velg `kilde = "sim"` for de ferdige tabellene.
3. Åpne fila med prosjektkoden, for eksempel `A1.py`. La standardvalget for `kilde` og `kontroll = False` stå. Velg **Terminal → Ny terminal**. Skriv `python A1.py` og trykk Enter. Bytt A1 med deres egen kode, for eksempel `python B1a.py`. På noen maskiner heter kommandoen `python3` eller `py`.
4. Se etter **SIMULERT OPPTAK** eller **SIMULERTE DATA** og filnavnet i terminalen. I A–C åpnes også figurer. Se bak det første vinduet hvis dere savner en figur. I D begynner dere med en tabell. Finn igjen én rad fra CSV-fila. **Lagre** figuren med diskettknappen før dere lukker alle figurvinduene.
5. Prøv endringen i kapitlet. Endre bare verdien til høyre for likhetstegnet. Behold anførselstegn rundt tekst. Skriv desimaltall med punktum i Python, for eksempel `0.25`. Lagre med **Ctrl+S** eller **⌘S**. I terminalen gjentar dere siste kommando med pil opp og Enter. Ta vare på kopier med navn som `A1_uke1.py` og merk figurer med forsøk og kilde.

**Vent med kontrollen.** Filene med `_kontroll` inneholder nye eller skjulte observasjoner. Skriv ned et tall med enhet eller et forventet utfall før dere bytter til `kontroll = True`. Sett tilbake til `False` når dere skal jobbe med den første serien igjen. Ikke bruk kontrollfila til å velge modellen.

## Hvis dere står fast

| Det dere ser | Prøv dette |
| --- | --- |
| `python` er ukjent | Prøv `python3` eller `py`. Mangler Python 3, bruk nettleseren nedenfor. |
| `No module named 'numpy'` eller `'matplotlib'` | Med nett, kjør `python -m pip install numpy matplotlib` i terminalen. Bruk samme Python-kommando som når dere kjører programmet. |
| `can't open file` eller `No module named 'les'` | Åpne den utpakkede **kode**-mappa. Se etter både prosjektfila og `les.py`. B1a og B1b trenger også `varme.py`. |
| Manglende CSV eller `KeyError` | Les siste feillinje. Sjekk filnavn, store og små bokstaver, skilletegn og kolonnenavn mot eksemplet. |
| Ingen endring i figuren | Sjekk at dere lagret samme fil som dere kjører, og lukk det gamle vinduet. |

## I nettleseren

Følg nettleserlenken i kapitlet i den bygde CTM-utgaven. På GitHub ser dere bare kildeteksten. Kjør eksemplet med **Shift + Enter**. Bruk **Filer → Åpne filer** i samme vindu til egne opptak. Sjekk navnet i lista også når dere har lagt til samme fil flere ganger. Ved bytte, endre navnet i koden og kjør på nytt. Etter omstart må dere velge filene igjen. Mangler kodevinduet, bruk lokal Python. Matematikkverksted har mer hjelp under «Jeg har måledata. Hvordan …?».

## Velg datakilde

Bruk **Run Python File** i VS Code eller terminalen. La originalene ligge urørt. I alle ti prosjektene kan dere velge mellom tre kilder.

- `"raa"` leser simulerte opptak på samme måte som egne filer.
- `"egen"` bruker opptakene dere angir. Lokalt regnes filnavn fra mappa `kode`, også hvis terminalen står et annet sted. Prøv for eksempel `tur1 = r"mine målinger/tur 1.csv"` eller hele stien som `tur1 = r"C:\Forsøk\tur 1.csv"`. På Mac kan dere bruke `r"/Users/ola/Downloads/tur 1.csv"`. I nettleseren bruker dere bare filnavnet.
- `"sim"` leser ferdige tabeller med semikolon. Disse er en reserve hvis en måling mangler. Skriv hva dere fortsatt vil måle. Ikke bland egne og simulerte resultater.

Mangler Git? Last ned [måleleseren som ZIP](https://github.com/Erasmus-CTM/ctm-libs/archive/2330f5c63bcf9867701567a44ee05a9f33e2e702.zip), pakk ut og åpne en terminal i mappa med `pyproject.toml`. Bruk samme Python som i VS Code og kjør `python -m pip install . matplotlib`. Gå tilbake til `kode` før dere starter.

## Fra EV3 til graf eller tabell

1. Bruk bare frigitt utstyr med godkjent program, klare bevegelsesgrenser og stoppfunksjon. Sjekk portene mot skissen og prøv et kjent mål. Ved fare, stopp straks. Uten godkjent utstyr bruker dere simuleringen.
2. I [Brick Studio](https://aacchhee.github.io/brickstudio/) velger dere **Registrer data**. Velg kanalene i kapitlet med samme sensormodus som i programmet. Bruk **Bare registrer** for passiv måling eller **Kjør kode og registrer** for et godkjent program. Tidsgrensen avslutter også programmet.
3. Vent til opptaket er ferdig. Velg **Oppdater → Lagre CSV** én gang per forsøk. Ta vare på originalen med det navnet dere fikk. Ved brutt forbindelse, koble til igjen og hent ferdige opptak. Merk avbrutte forsøk separat.
4. Sjekk én verdi mot en fysisk referanse. Skriv inn filnavn og mål fra notatene i startprogrammet. Kjør med `kilde = "egen"`. Koden regner om enhetene i minnet. La kommaene stå og unngå å lagre originalen fra et regneark.
5. Kontroller kilden og forsøket i utskriften. Ved feil, les siste linje. Sjekk måletype, fortegn, tidshull og gjentatte verdier. Ta en ny måling eller velg simulering selv og fortsett fra samme oppgave. Lukk gamle figurer før dere bytter.

I originalen står `elapsed_ms` for tiden i millisekunder ved slutten av hver avlesningsrunde. Del på 1000 for sekunder. Sensorene leses etter tur. Den første raden kan være tatt før programstart. Ønsket intervall er ingen garanti. Motorens fart i prosent kan ikke gi pådraget. Skriv ned innstillingene separat.

| Valg | Eksempel på råfelt | Før videre |
| --- | --- | --- |
| distance | `p4_range_mm` | mm, undersøk 2550 som mulig manglende ekko |
| reflection / ambient | `p3_light_pct` / `p3_ambient_pct` | reflektert lys / omgivelseslys i % |
| degrees | `B_deg`, `C_deg` | trekk fra første verdi før omregning |
| color / touch | `p3_color_id` / `p1_pressed` | oversett farge etter egen prøve, bryter 0 eller 1 |

**Eksempel for B1b.** Ved 600 ms viser råfila 425 mm og motorvinklene 110° og 92°. Hvis startvinklene var 150° og 130°, er endringene −40° og −38°. Med målt omkrets 175 mm gir hjulene en forflytning på omtrent 19 mm etter 0,6 s. I A3 fører dere i stedet én rad per avsluttet tur.

[Brick Studio · Record measurements](https://github.com/aacchhee/brickstudio/blob/main/classroom/README.md#record-measurements) · [EV3 · Recording](https://github.com/aacchhee/ev3-libs/blob/main/CAPTURE.md). Sjekk på selve enheten at opptak, kanalvalg, tidsoppløsning og eksport fungerer.


## Hvilket opptak kan jeg bruke?

Start med vanlige sensor- og motorkanaler og egne notater. Med CTMs måleleser (`ctm_data`) kan dere også bruke opptak med programvariabler og hendelser. Muligheten til å registrere dem avhenger av versjonen av Brick Studio. Mangler leseren i nettleseren, bruk lokal Python med `requirements.txt` eller velg `"sim"` for ferdige tabeller.

Under står mulige navn til utprøving. Sjekk navnet og betydningen i stasjonsprogrammet før bruk. Et tomt felt er ukjent, også når 0 er et gyldig svar. Et merke har tid og tilstand, men ingen sensorverdier. Ved samme tid må rekkefølgen mellom merkene bevares. Sjekk mot en entydig avlesning i nærheten.

| Prosjekt | Valgfrie felt eller merker til utprøving |
| --- | --- |
| A1, B2 | `v_row` og `v_col` er rad og fysisk kolonne 0–10. `v_ready` er 1 når vogna står klar. |
| A3 | `v_power_pct` og `v_duration_s` er avtalt pådrag og planlagt tid. Behold målebånd og stoppmåte separat. |
| B1a, B1b | Ingen nødvendige tilleggsfelt. Behold egne mål for hjul og startmerke. |
| A2 | `v_ready` er 1 i ro. Kontroller retning mot vinkelplanen. |
| C1, C2 | Ingen nødvendige tilleggsfelt. Et merke i et program kan ikke bekrefte tidspunktet i en video. |
| D1 | `v_place` er plassen ved stopp. Kode 1 er stopp, 2 godkjent og 3 avvist. |
| D3 | `v_b`, `v_u`, `v_g`, `v_k` er de fire bitene før hendelsen. For `v_cargo` betyr 0 tom, 1 ulv, 2 geit, 3 kål og 4 ukjent. Se [hendelsene i D3](D3.md). |
