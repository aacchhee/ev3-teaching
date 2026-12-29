# B1b · Robotens fart

**Når blir farten fra ultralyd mest lik farten fra hjulene, også når bilen bremser?** Dere måler avstand over tid, glatter avstanden og tester et valgt antall steg på en annen tur.

[Velg prosjekt](valg.md) · [Bil og skisse](utstyr/bil.md) · [Startprogram](kode/B1b.py) · [Kjør og mål](data.md)

Bruk `kilde = "egen"` etter opptak. Hvis ekkoet faller ut eller bilen er opptatt, behold råfilene og bruk `"sim"` i B1b.py fra samme steg.

## Uke 4 · Fra vegg til tidsserie

Bygg bilen med frontsensor mot veggen. Rygg med fri bane, skift fart og brems helt ned. Ta opp tid, avstand og begge vinkelendringer fra start. Ta en ny tur med samme forløp og legg den bort. Sjekk fortegn, tidshull og antall ulike målinger under bremsing på [første tur](kode/sim_B1b.csv). Lagre avstandsplottet ved å sette inn `plt.figure()`, `plt.plot(t, s)`, `plt.xlabel("Tid (s)")` og `plt.ylabel("Avstand (mm)")` på hver sin linje rett før `plt.show()`. Marker hvor farten ser ut til å endre seg.

## Uke 5 · Samme tidsintervall

1. Bruk «Derivasjon og målestøy» i PDE. En endring fra 310 til 316 mm på 0,05 s gir 120 mm/s. Hva betyr 1 mm feil i slutten av intervallet? Regn for hånd på ett intervall i egen serie, også med hjulene.
2. Bruk [varmemalen](varme.md) på avstanden **før** derivasjon. Velg $h$ etter måletidene. Hver hastighet er $Δs/h$ og tegnes midt i intervallet. Bruk samme endepunkter for hjulene. Sammenlign tidssteg ved lik diffusjonstid.
3. Bytt `steg` og lag en tabell for rådata, moderat og sterk glatting. For eksempel gir `np.mean(abs(v[2:-2] - vh[2:-2]))` gjennomsnittlig absolutt avvik i mm/s uten to intervaller i hver ende. Velg utsnitt før kontrollen og behold bremsingen. Lagre tabell og figuren der bremsingen synes best.

## Uke 6 · Forutsi minste avvik

Skriv hvilket av de tre valgene dere tror gir minst avvik og hvorfor. Åpne [neste tur](kode/sim_B1b_kontroll.csv) med `kontroll = True`. Beregn alle tre avvikene på nytt. Sammenlign tidspunktet for fartsfallet og feilen under bremsing. Kan sensoren reagere sent? Kan hjulene spinne selv om bilen knapt flytter seg?

**Videre** · Gjenta sammenligningen med dobbelt så lange intervaller ved samme diffusjonstid og $κ$. **Vis fram** kilde, fartskurver, rangering før og etter og avvik i mm/s. **Til hver enkelt** · Hvorfor er hjulene en sammenligning med usikkerhet?
