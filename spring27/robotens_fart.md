# Robotens fart

**Hvor fort rygger bilen idet den begynner å bremse?**

En LEGO-bil rygger bort fra en vegg og bremser. En sensor måler avstanden til veggen 20 ganger i sekundet, og fra avstandene skal dere finne farten. Små målefeil gjør fartskurven hakkete. Etter tre uker skal dere kunne dempe hakkene uten at bremsingen forsvinner.

::: {.nett}
[Velg prosjekt](valg.md) · [Bilen og hjulprøven](utstyr/bil.md)
:::

![Kjørebase med to runde ultralydøyne foran mellom hjulene](bilder/avstand.png)
*Mens bilen rygger, måler sensoren avstanden til veggen og motortellerne følger hvert sitt hjul.*

## Før dere begynner

**Målingen.** Ultralydsensoren foran på bilen måler avstanden til veggen i millimeter. Motorene teller samtidig hvor mange grader hjulene har dreid, og det gir en egen fart. Dermed kan dere kontrollere den ene farten mot den andre.

**Matematikken.** Fart er endring i avstand delt på tid. Øker avstanden fra 200 til 205 mm på 0,05 s, er farten 5/0,05 = 100 mm/s. Blir den siste avstanden målt 1 mm for lang, får vi 120 mm/s. Én millimeter feil i avstanden gir 20 mm/s feil i farten. Jo kortere tid det er mellom målingene, desto verre blir det.

Derfor **glatter** vi avstandene først. Hver verdi $M$ flyttes et stykke mot naboene $V$ og $H$.

$$
M_{\text{ny}}=M+\tfrac14\,(V-2M+H)
$$

Ligger én verdi 4 mm for høyt mellom to riktige naboer på samme nivå, er feilen 2 mm etter ett steg. Regelen er ett tidssteg i **varmeligningen** $u_\tau=\kappa u_{xx}$, som beskriver hvordan varme jevner seg ut i en stav. Glatter dere for lenge, jevnes også selve bremsingen ut.

| Uke | Spørsmål | Matematikk |
| ---- | ----------- | ------------ |
| 4 | Når endrer bilen fart? | Derivasjon av måledata |
| 5 | Hvilken glatting gir best samsvar med hjulene? | Varmeligningen som filter |
| 6 | Holder rangeringen på neste tur? | Kontroll mot nye målinger |

## Kom i gang

::: {.nett}
Alt skjer her på siden. Klikk i et kodevindu og trykk **Shift + Enter**. Eksempelmålinger ligger klare, så dere kan gå rett til uka dere jobber med.

Vil dere heller jobbe på egen maskin? [Last ned hele prosjektet](pakker/robotens_fart.zip). Der ligger de samme oppgavene som Jupyter-notatbok og som vanlige Python-filer.
:::
::: {.maskin}
Klikk i en kodecelle og trykk **Shift + Enter**. Eksempelmålinger følger med, så dere kan gå rett til uka dere jobber med.
:::

### Egne målinger {#opptak}

Vent med dette til bilen er klar.

1. **Bygg** [bilen med ultralyd foran](https://aacchhee.github.io/brickstudio/?view=guides&robot=driving-base&lang=nb). Gjør [hjulprøven og ekkosjekken](utstyr/bil.md). Fronten skal vende mot veggen, med fri bane bak.
2. **Kjør to like turer.** Åpne [robotprogrammet](robot/robotens_fart.py) i Brick Studio. Velg **Registrer data** og så **Kjør kode og registrer**. Kall opptaket `tur1` og velg [**Send til prosjektet**]{.nett}[**Lagre CSV**. Legg fila i mappa `opptak`]{.maskin}. Kjør én gang til fra samme merke uten å endre programmet og kall opptaket `tur2`. Vent med å se på den til uke 6.
3. **Skriv inn målet.** Fyll inn hjulomkretsen i mm. Bytt `egne=False` til `egne=True` og kjør cellen. Nå bruker alle ukene målingene deres.

::: {#egne .ukekode prosjekt="robotens_fart" program="maalinger"}
:::

<details>
<summary>Hvis en tur ikke vil være med</summary>

- Hele turen må være med, fra bilen står stille før start til den har stanset igjen.
- Viser sensoren 2550 mm, mangler ekkoet. Sjekk at veggen er hard og rett, og kjør turen på nytt.
- Programmet skriver når roboten fikk beskjed om å bremse. Hjulene ruller litt til. Når står de helt stille?

Med `egne=False` er dere tilbake til eksempelmålingene. Skriv på figurene hvilke målinger som er simulerte.

</details>

## Uke 4 · Når endrer bilen fart?

**Finn tidsrommet der bilen bremser.** Det skal dere bruke til å undersøke hvor godt beregningene fanger opp en rask endring. Først må dere vite hvor mange forskjellige målinger dere faktisk har i dette tidsrommet.

### Hvor ofte får dere en ny avstand?

Kjør programmet under. Utskriften viser radene i det grå feltet, med tid, avstand til veggen og hvor mange grader hvert hjul har dreid. Velg to rader etter hverandre og trekk tidene fra hverandre. Flytt det grå feltet med `fra_s` og `til_s` og gjør det samme noen steder rundt bremsingen. Er tidsstegene jevne?

Når en avstand gjentas på flere rader, hva vet dere da om bilens bevegelse mellom avlesningene? Sammenlign med endringene i hjulvinklene på de samme radene.

### Legg det grå feltet over bremsingen

::: {#python-4 .ukekode prosjekt="robotens_fart" program="uke4"}
:::

Øverst ser dere avstanden til veggen, nederst farten bort fra den. Finn et lite hakk i avstandskurven. Hva skjedde med farten rett før og rett etter hakket?

Bruk `fra_s` og `til_s` til å markere et tidsrom som dekker bremsingen. Les av antall målinger og antall ulike avstander i utsnittet. Er det nok punkter til å se fartsfallet?

**Lagre figuren** med merkene deres for fartsendringene. Noter grensene for det grå feltet. Når dere senere sammenligner flere forsøk på samme tur, skal grensene ligge fast.

## Uke 5 · Hvilken glatting gir best samsvar med hjulene?

**Velg tre innstillinger som dere vil prøve på tur 2.** En innstilling kan gi godt samsvar det meste av turen og likevel beskrive bremsingen dårlig. Derfor skal dere måle avviket to steder.

### Regn ut to hastigheter i samme intervall

En avstand som øker fra 310 til 316 mm på 0,05 s, gir en fart på 120 mm/s. Hva skjer med svaret hvis den siste avstanden er 1 mm for stor? Bruk «Derivasjon og målestøy» i PDE.

Regn så på ett intervall fra deres egen serie. Finn farten fra ultralyd og fra hjul. I [hjulformelen](utstyr/bil.md) bruker dere forskjellen mellom de samme to radene i hver vinkelkolonne. Del begge forflytningene på den samme tiden.

### Glatt avstanden før dere deriverer

Skriv inn tidsrommet fra uke 4 i `fra_s` og `til_s`. I funksjonen `fart` trekker `np.diff` hver avstand fra den neste.

1. Velg et jevnt tidsintervall $h$ i sekunder ut fra måletidene. Bruk [varmemalen](varme.md) på avstanden til veggen. Hold kjøretiden og den kunstige diffusjonstiden fra hverandre.
2. Finn farten $\Delta s/h$ fra den glattede avstanden. Programmet tegner hver fart midt i intervallet og bruker de samme endepunktene for hjulene.
3. Velg et positivt antall steg og se etter «Største forskjell med halvert tidssteg» i utskriften. Her sammenlignes to beregninger ved lik diffusjonstid. Hvor stor er forskjellen i mm?

::: {#python-5 .ukekode prosjekt="robotens_fart" program="uke5"}
:::

### Sammenlign hele turen og bremsingen

Prøv for eksempel `steg` lik 0, 3, 16 og 32 med samme $h$ og $r$. Nå endrer dere hvor lenge glattingen virker.

Utskriften viser **gjennomsnittlig absolutt avvik** mellom de to hastighetene. Hvis forskjellene er −3 og 5 mm/s, blir avviket $(3+5)/2=4$ mm/s. Hva ville skjedd om dere beholdt fortegnene i gjennomsnittet?

Lag en tabell med én rad per innstilling og to kolonner for avvik i mm/s. Den første gjelder turen uten de to ytterste intervallene i hver ende. Den andre gjelder bare det grå feltet.

**Velg tre innstillinger, inkludert 0 steg.** Behold tabellen og figuren der bremsingen synes best. Er det den samme innstillingen som gir minst avvik i begge kolonnene?

## Uke 6 · Holder rangeringen på neste tur?

**Forutsi hvilken av de tre innstillingene som gir minst avvik på en ny tur.** Skriv ett valg for turen samlet og ett for bremsingen. Begrunn begge med det dere så i uke 5.

### Prøv valgene uten å flytte grensene mellom forsøkene

Sett nå `kontroll = True` for å lese tur 2. Sjekk at det grå feltet dekker bremsingen på denne turen. Bruk samme utsnitt for alle tre innstillingene og fyll ut de to avvikskolonnene på nytt.

::: {#python-6 .ukekode prosjekt="robotens_fart" program="uke6"}
:::

### Se etter tegn til forsinkelse

Sammenlign rangeringen med det dere ventet. På hvilken kurve begynner farten å falle først? Hva kan en sen reaksjon i ultralydsensoren forklare? Hvordan ville det sett ut hvis hjulene spant mens bilen knapt flyttet seg?

**Vil dere undersøke tidsoppløsningen?** Gjenta sammenligningen med dobbelt så lange intervaller $h$. Behold samme diffusjonstid og $\kappa$ ved å justere $r$ eller tidssteget som i varmemalen.

## Vis fram bremsingen

Si om målingene er egne eller simulerte. Vis fartskurvene og avvikene i mm/s. Bruk rangeringen før og etter kontrollen til å forklare hvilken innstilling dere ville valgt for å studere bremsingen.

**Til hver enkelt** · Hvorfor er det usikkerhet også i farten dere finner fra hjulene?

<details>
<summary>Om modellen og bildekilder</summary>

Bygger på [LEGO Education, Robot Educator](utstyr/bil.md). Tilpasset og tegnet av Andrey Chesnokov, Brick Studio · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [LDraw-deler og lisenser](https://github.com/aacchhee/ev3-models/blob/main/ldraw/AUTHORS.md).

</details>
