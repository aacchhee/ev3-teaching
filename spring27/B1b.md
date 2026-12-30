# B1b · Robotens fart

**Når blir farten fra ultralyd mest lik farten fra hjulene, også når bilen bremser?** Dere måler avstand over tid, glatter avstanden og tester et valgt antall steg på en annen tur.

[Velg prosjekt](valg.md) · [Bil og skisse](utstyr/bil.md) · [Startprogram](kode/B1b.py) · [Kjør og mål](data.md) · [Prøv B1b i nettleseren](nett/B1b.qmd)

![Kjørebase med to runde ultralydøyne foran mellom hjulene](bilder/avstand.png)
*Digital prototype, ikke fysisk prøvd. Sensoren vender mot veggen mens bilen rygger.*

Bygger på [LEGO Education, Robot Educator](utstyr/bil.md). Tilpasset og tegnet av Andrey Chesnokov, Brick Studio · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [LDraw-deler og lisenser](https://github.com/aacchhee/ev3-models/blob/main/ldraw/AUTHORS.md).

**Fra to opptak til én sammenligning.** Sjekk ekkoet i ro ved to avstander med 100 mm forskjell. Mål hjulomkretsen som i [hjulprøven](utstyr/bil.md). I Brick Studio velger dere avstand på 4 (mm) og grader på B og C. Prøv 50 ms. La det være tid til ro før start, hele bremsingen og ro etterpå. Lagre én CSV for hver tur. Ingen programvariabler eller hendelser trengs.

**Valgfri sjekk.** I et foreslått oppsett betyr `v_fase` lik 0 venting, 1–3 ulike fartsnivåer, 4 bremsing og 9 avbrutt tur. Hendelse 4 markerer bremsekommandoen. Sjekk betydningen mot programmet på stasjonen. Med fasefelt skal dere se hele rekken fra 0 til 4 i rekkefølge. Kontroller minst tre avlesninger i ro ved hver ende og ett helt sekund i ro etter bremsingen. Ved avbrudd må dere ta en ny tur selv om fila kan åpnes. Velg et utsnitt rundt bremsingen og finn siste endring i hjulvinklene. Hvor lenge rullet bilen etter kommandoen?

Sett `tur1` og `tur2` til filnavnene, `omkrets_mm` til eget mål og `kilde = "egen"`. Sjekk endring i grader fra første rad på hvert hjul. Bruk −1 for en teller som avtar ved rygging og +1 for en som øker. Viser første rad 150° og 130° og neste 110° og 92°, bruker vi 40° og 38°. Med 175 mm omkrets får vi $175(40+38)/720$ mm. Sjekk ett slikt intervall i deres egen fil.

Se etter like avlesninger og ujevne tidssteg. Sett `periode_ms` lik ønsket intervall. Ved mulig ekkotap (2550 mm) eller gap over 1,75 ganger perioden, se på de oppgitte tidene i originalen. Velg et sammenhengende område med `del_s` i sekunder uten slike feil. Mangler selve bremsingen, rett opp sensoren og mål på nytt. Behold originalene. Velg `"raa"` for [simulert opptak](kode/raadata/sim_B1b_1.csv) eller `"sim"` for ferdig tabell ved samme steg.

**Første kjøring** · Kjør `python B1b.py` med `"raa"`. Sett `steg = 0` og kjør igjen. Øverst ser dere avstanden, nederst farten. Det grå feltet er et tidsrom dere kan endre med `fra_s` og `til_s`.

## Uke 4 · Fra vegg til tidsserie

Bygg bilen med frontsensor mot veggen. Rygg med fri bane, skift fart og brems helt ned. Ta opp tid, avstand og begge vinkelendringer fra start. Ta en ny tur med samme forløp og legg den bort. Sjekk fortegn, tidshull og antall ulike målinger under bremsing på [første tur](kode/sim_B1b.csv). Finn to rader etter hverandre og trekk tidene fra hverandre. Hvor ofte kommer en ny verdi? Lagre figuren og marker hvor farten ser ut til å endre seg. Med egne målinger velger dere et grått felt som dekker bremsingen.

## Uke 5 · Samme tidsintervall

1. Bruk «Derivasjon og målestøy» i PDE. En endring fra 310 til 316 mm på 0,05 s gir 120 mm/s. Hva betyr 1 mm feil i slutten av intervallet? Regn for hånd på ett intervall i egen serie, også med hjulene. Bruk forskjellen mellom de to radene i hver vinkelkolonne i [hjulformelen](utstyr/bil.md).
2. Bruk [varmemalen](varme.md) på avstanden **før** derivasjon. Velg $h$ etter måletidene. Hver hastighet er $Δs/h$ og tegnes midt i intervallet. Bruk samme endepunkter for hjulene. Sammenlign tidssteg ved lik diffusjonstid.
3. Prøv for eksempel 0, 3, 16 og 32 steg. Utskriften sammenligner fart fra ultralyd med fart fra hjulene. Ved forskjellene −3 og 5 mm/s blir gjennomsnittlig absolutt avvik $(3+5)/2=4$ mm/s. Hvorfor tar vi absoluttverdien?
4. Lag en tabell med antall steg, avvik uten de to ytterste intervallene i hver ende og avvik i det grå feltet. Velg tre innstillinger til kontrollen, inkludert 0. Behold samme utsnitt for alle tre. Lagre figuren der bremsingen synes best.

## Uke 6 · Forutsi minste avvik

Skriv hvilket av de tre valgene dere tror gir minst avvik over turen og hvorfor. Vil dere velge det samme under bremsingen? Åpne [neste tur](kode/sim_B1b_kontroll.csv) med `kontroll = True`. Beregn alle tre avvikene på nytt. Sammenlign tidspunktet for fartsfallet og feilen under bremsing. Kan sensoren reagere sent? Kan hjulene spinne selv om bilen knapt flytter seg?

**Videre** · Gjenta sammenligningen med dobbelt så lange intervaller ved samme diffusjonstid og $κ$. **Vis fram** kilde, fartskurver, rangering før og etter og avvik i mm/s. **Til hver enkelt** · Hvorfor er hjulene en sammenligning med usikkerhet?
