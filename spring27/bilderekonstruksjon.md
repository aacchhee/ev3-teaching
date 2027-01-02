# Bilderekonstruksjon

[Papirskanner i Brick Studio](https://aacchhee.github.io/brickstudio/?view=guides&robot=paper-scanner&lang=nb)

**Ni piksler midt i et bilde er borte. Kan dere tegne dem inn igjen hvis dere bare får se rammen rundt?**

En LEGO-skanner leser et gråtonebilde rute for rute. Så skjuler vi ni ruter, og dere regner dere fram til dem ut fra de 16 rutene rundt. På samme måte kan man reparere en ripe i et gammelt fotografi. Dere prøver på to steder. Det ene har en jevn overgang fra mørkt til lyst, det andre en skarp kant. Hvilket tror dere blir lettest?

[Velg prosjekt](valg.md) · [Skanner og skisse](utstyr/skanner.md) · [Bilde](ark/bilderekonstruksjon.pdf) · <a href="notatboker/bilderekonstruksjon.ipynb" download>Jupyter-notatbok</a> · [Kjør og mål](data.md)

![Bevegelig målehode på tvers av et rutet ark i skanneren](bilder/skanner.png)
*Målehodet leser én rad om gangen. Hvert stopp gir lysverdien til én piksel i bildet.*

## Før dere begynner

**Målingen.** Hver rute i bildet er én **piksel**. Skanneren lyser på papiret og måler hvor mye lys som kommer tilbake, i prosent. Mørke ruter gir lave tall, lyse gir høye. Arket er skannet to ganger, så dere kan se hvor mye en måling varierer før dere vurderer en rekonstruksjon.

**Matematikken.** Når vi ikke vet noe annet, er det rimelig at en rute ligner på naboene. Vi setter den lik gjennomsnittet av naboene til venstre, til høyre, over og under. Med naboene 20, 30, 30 og 40 blir verdien 30.

Alle de ni rutene har minst to naboer som også er skjult. Derfor begynner vi med en gjetning for alle ni og regner runde etter runde til tallene slutter å endre seg. Da har vi en tilnærmet løsning av **Laplaces ligning**, $u_{xx}+u_{yy}=0$. Den samme ligningen gir temperaturen inne i en plate når vi bare kjenner temperaturen langs kanten. Rutene rundt hullet kaller vi **randen**.

| Uke | Spørsmål | Matematikk |
| ---- | ----------- | ------------ |
| 4 | Ligger kanten på samme sted begge gangene? | Randverdier |
| 5 | Hvordan fyller vi ni ukjente ruter? | Laplaces ligning og iterasjon |
| 6 | Hva lå under masken? | Avvik mellom modell og måling |

## Kom i gang

Hver uke har et eget kodevindu her på siden. Klikk i koden og trykk **Shift + Enter**. Dere kan gå rett til uka dere jobber med. Ta med egne valg fra forrige uke ved å skrive dem inn i det nye vinduet.

<details>
<summary>Egne skanninger · fra 121 stopp til en ramme rundt hvert hull</summary>

Følg [skissen for skanneren](utstyr/skanner.md). Sjekk at dere kan skille mørkt, grått og lyst med sensor 3. Skann samme bilde to ganger. Stans ved skjev mating, fastkjøring eller strekk i kabelen.

**Hvilke avlesninger hører til bildet?**

Åpne `A1_B2.py` i Brick Studio og velg **Kjør kode og registrer**. Velg motorgrader på B og C, reflektert lys på 3 og variablene `row`, `col` og `ready`. Bruk 25 ms og 300 s uten hendelser.

- Behold begge originalfilene. I første rad er programvariablene tomme. Bare avlesninger med `v_ready = 1` hører til en piksel. De to siste radene skal begge ha `v_ready = 2`.
- Vogna stanser i rute (10,10). Før neste skanning må dere stille den tilbake til startposisjonen 4 mm fra bryterkontakten som vist på [skissen](utstyr/skanner.md). Legg inn arket på nytt. Noter hvilket filnavn som hører til hver skanning.
- Har dere manuelle opptak uten programvariabler, skal hver fil bare inneholde de 121 stoppene. Første rad starter øverst til venstre. Retningen skifter for hver rad.

**Hvor ligger et stopp?**

Finn første stabile stopp med `v_ready = 1`, `v_col = 0` og `v_row = 0` i **hver fil**. Skriv ned `B_deg` og `C_deg` der som `null`. Tellerne kan ha ulike startverdier de to gangene.

Finn endringen i B fra (0,0) til (10,0) og endringen i C fra (0,0) til (0,10). Del begge på ti. Da har dere `trinn` i grader per rute med fortegn. På denne skanneren venter vi omtrent +102° på begge motorene.

**Er det én verdi i hver rute?**

De tre siste vinkelparene ved hvert automatisk stopp skal være like. De tre lysmålingene kan variere med høyst fire prosentpoeng. Programmet bruker den siste verdien én gang. Mangler et punkt, sjekk nullstilling, stopp og mating.

**To opptak av samme bilde**

Følg [eksemplet med to CSV-filer](#opptak). Velg `forsok` før hver kjøring. Sjekk at hver skanning har 103 synlige og 18 skjulte punkter. Hvis arket glir eller riggen er opptatt, ta vare på filene og fortsett med `kilde = "sim"`. Merk hvilken kilde dere bruker.

</details>

## Uke 4 · Ligger kanten på samme sted begge gangene?

**Finn ut hvor godt de to skanningene stemmer overens før dere fyller hullene.** Hvis arket har flyttet seg litt, kan en lys rute havne på den mørke siden av kanten. Da vil to målinger av samme rute kunne bli svært ulike.

### Finn de to rammene

Hvert utsnitt består av fem rader og fem kolonner. De 16 punktene langs ytterkanten utgjør **randen**. Innenfor ligger et hull på tre ganger tre punkter. Begge utsnittene går fra rad 3 til rad 7 på arket.

| Utsnitt | Kolonner på arket | Skjult i rad 4–6 |
| --- | --- | --- |
| `venstre = 0` · jevn overgang | 0–4 | Kolonne 1–3 |
| `venstre = 6` · skarp kant | 6–10 | Kolonne 7–9 |

Sjekk i [arbeidstabellen](kode/sim_bilderekonstruksjon.csv) at kolonnene er ordnet etter sted, også på radene der målehodet gikk motsatt vei.

### Tegn det dere faktisk kjenner

Prøv de to simulerte skanningene av [det samme bildet](ark/bilderekonstruksjon.pdf).

::: {#python-4 .ukekode prosjekt="bilderekonstruksjon"}
[Last ned bilderekonstruksjon.py](kode/bilderekonstruksjon.py){download="bilderekonstruksjon.py"}
:::

De lyseblå rutene i bildet er skjult. Finn dem igjen i tabellen, der de er merket `nan`. Hvor mange målinger langs kanten har dere å bygge på?

1. Start med `forsok = "ark1"`. Prøv begge verdiene av `venstre`. Tegn randen i hvert utsnitt og la de ni indre rutene stå tomme.
2. Bytt til `forsok = "ark2"` og gjenta. Nå har dere to skisser av hver overgang.
3. Følg rad 3 og rad 7 på skissene. Hvor skifter bildet fra mørkt til lyst? Sammenlign plasseringen av kanten og lysverdiene i samme rute i de to skanningene.

**Ta vare på randskissene** og velg hvilken skanning dere vil undersøke først. Hvor stor forskjell mellom to lysverdier er det rimelig å legge vekt på etter det dere så?

## Uke 5 · Ni ukjente og fire naboer

**Lag et forslag til de ni manglende verdiene i hvert utsnitt.** Dere skal også avgjøre når det er liten vits i å regne en runde til. Her får dere bruk for sammenligningen av de to skanningene.

### Hvordan fyller vi én rute?

I «Laplaces ligning» og «Fra temperaturkart til bilde» i PDE møter dere ligningen

$$
u_{xx}+u_{yy}=0.
$$

På et kvadratisk gitter uten kilder bruker vi en tilnærming der hvert indre punkt er gjennomsnittet av naboene til venstre, til høyre, over og under. Diagonalene er ikke med. Med naboverdiene 12, 20, 24 og 28 blir gjennomsnittet 21.

Start med `venstre = 0` og `steg = 1`. I tabellen «Start» har alle ni hull fått gjennomsnittet av de 16 randverdiene. Finn ruta i andre rad og andre kolonne **i denne tabellen**. Hvilke av naboene er målt, og hvilke er foreløpige anslag?

::: {#python-5 .ukekode prosjekt="bilderekonstruksjon" program="naboverdier"}
[Last ned naboverdier.py](kode/naboverdier.py){download="naboverdier.py"}
:::

Regn ut neste verdi for hånd. Finn igjen de fire leddene i koden og sjekk mot samme plass i tabellen etter ett steg.

### Hvor mange runder trengs?

Randen ligger fast. I hver runde beregner programmet alle ni nye verdier fra **den samme gamle tabellen**. Hva kunne skjedd dersom dere tok i bruk en ny verdi straks den var beregnet?

Øk `steg` fra 1 til 5 og videre. Les av «Største endring i siste steg». Velg en grense i prosentpoeng for når dere vil stoppe, og begrunn den med målenøyaktigheten fra uke 4.

### Hvor tror dere feilen blir størst?

Gjenta med `venstre = 6`. Lagre begge rekonstruksjonene. Marker hvor dere tror det største avviket ligger, og skriv hvilket felt dere tror får minst gjennomsnittlig absolutt avvik. Gjør dette før dere henter de skjulte verdiene.

## Uke 6 · Hva lå under masken?

**Undersøk om en liten endring i siste runde også betyr at bildet stemmer med originalen.** Nå trenger dere de ni målingene som ble lagt til side for akkurat det utsnittet dere reparerte.

### Les avvikskartet

Behold `forsok`, `venstre` og antall steg fra rekonstruksjonen. Sett `kontroll = True` for å hente [de skjulte punktene](kode/sim_bilderekonstruksjon_kontroll.csv) fra samme skanning. Legg originalen, rekonstruksjonen og avvikskartet ved siden av hverandre.

::: {#python-6 .ukekode prosjekt="bilderekonstruksjon" program="bildekontroll"}
[Last ned bildekontroll.py](kode/bildekontroll.py){download="bildekontroll.py"}
:::

Avviket i hver rute er målt minus anslått verdi. Hvor ble bildet for lyst, og hvor ble det for mørkt? Lå den største feilen der dere hadde satt merket?

### Sammenlign feltene og skanningene

Bruk de ni avvikene i utskriften. Summer absoluttverdiene og del på ni. Hvorfor bør dere utelate de 16 randpunktene? Før opp gjennomsnittlig absolutt avvik i prosentpoeng for begge feltene.

Gjenta med den andre skanningen og samme regel for når dere stopper. Sammenlign avvikskartene med skissene fra uke 4. Hvilke feil går igjen, og hvilke kan skyldes forskjeller mellom skanningene?

**Vil dere prøve på et høydekart?** Skjul en topp, for eksempel i et kart fra [Fjellkartlegging](fjellkartlegging.md). Hva skjer hvis alle verdiene på randen er lavere enn toppen?

## Vis fram bildene

Vis kilden og begge bildeparene. Bruk anslagene, kontrollmålingene og avvikskartene til å forklare hvilke detaljer dere klarte å gjenskape.

**Til hver enkelt** · Hvordan kan siste oppdatering være liten selv om bildet er feil?

## Egne målinger {#opptak}

{{< include nett/_hjelp/bilderekonstruksjon.md >}}

<details>
<summary>Om modellen og bildekilder</summary>

Bygger på [Javier O. Cordero Pérez og University of Puerto Rico at Arecibo](https://javiercordero.info/software/ev3-image-scanner/). Tilpasset og tegnet av Andrey Chesnokov, Brick Studio · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [LDraw-deler og lisenser](https://github.com/aacchhee/ev3-models/blob/main/ldraw/AUTHORS.md).

</details>
