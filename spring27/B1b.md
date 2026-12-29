# B1b · Robotens fart

**Når blir farten fra ultralyd mest lik farten fra hjulene, også når bilen bremser?** Dere måler avstand over tid, glatter avstanden og tester et valgt antall steg på en annen tur.

[Velg prosjekt](valg.md) · [Bil og skisse](utstyr/bil.md) · [Startprogram](kode/B1b.py) · [Kjør og mål](data.md)

Bruk `kilde = "egen"` etter opptak. Hvis ekkoet faller ut eller bilen er opptatt, behold råfilene og bruk `"sim"` i B1b.py fra samme steg.

**Første kjøring** · Kjør `python B1b.py` med `"sim"`. Sett `steg = 0` og kjør igjen. Øverst ser dere avstanden, nederst farten. Det grå feltet er et tidsrom dere kan endre med `fra_s` og `til_s`.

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
