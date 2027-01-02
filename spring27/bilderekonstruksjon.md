# Bilderekonstruksjon

**Ni piksler midt i et bilde er borte. Kan dere tegne dem inn igjen hvis dere bare får se rammen rundt?**

En LEGO-skanner leser et gråtonebilde rute for rute. Så skjuler vi ni ruter, og dere regner dere fram til dem ut fra de 16 rutene rundt. På samme måte kan man reparere en ripe i et gammelt fotografi. Dere prøver på to steder. Det ene har en jevn overgang fra mørkt til lyst, det andre en skarp kant. Hvilket tror dere blir lettest?

::: {.nett}
[Velg prosjekt](valg.md) · [Skanneren](utstyr/skanner.md) · [Bildet](ark/bilderekonstruksjon.pdf)
:::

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

::: {.nett}
Alt skjer her på siden. Klikk i et kodevindu og trykk **Shift + Enter**. Eksempelmålinger ligger klare, så dere kan gå rett til uka dere jobber med.

Vil dere heller jobbe på egen maskin? [Last ned hele prosjektet](pakker/bilderekonstruksjon.zip). Der ligger de samme oppgavene som Jupyter-notatbok og som vanlige Python-filer.
:::
::: {.maskin}
Klikk i en kodecelle og trykk **Shift + Enter**. Eksempelmålinger følger med, så dere kan gå rett til uka dere jobber med.
:::

### Egne målinger {#opptak}

Vent med dette til skanneren er klar.

1. **Bygg** [papirskanneren](https://aacchhee.github.io/brickstudio/?view=guides&robot=paper-scanner&lang=nb) og gjør [sjekkene før første ark](utstyr/skanner.md). Skriv ut [bildet](ark/bilderekonstruksjon.pdf) i 100 %.
2. **Skann bildet to ganger.** Åpne [robotprogrammet](robot/bilderekonstruksjon.py) i Brick Studio. Sjekk at `tillegg` har verdien dere fant under innmatingen. Velg **Registrer data** og så **Kjør kode og registrer**. Trykk og slipp midtknappen innen 8 s. Ved `50 mm? Hoyre` skal begge bakhjørnene være innen 1 mm fra merkene. Trykk og slipp høyre knapp innen 10 s hvis begge treffer, ellers **Tilbake**. Det tar inntil fem minutter. Stans ved skjev mating, fastkjøring eller strekk i kabelen. Kall opptaket `ark1` og velg [**Send til prosjektet**]{.nett}[**Lagre CSV**. Legg fila i mappa `opptak`]{.maskin}. Still vogna tilbake til 4 mm fra bryteren, legg inn arket på nytt og skann en gang til. Det opptaket heter `ark2`.
3. **Bytt til egne målinger.** Bytt `egne=False` til `egne=True` og kjør cellen. Nå bruker alle ukene målingene deres.

::: {#egne .ukekode prosjekt="bilderekonstruksjon" program="maalinger"}
:::

<details>
<summary>Hvis skanningen ikke vil være med</summary>

- Skanneren stopper 121 steder. Programmet holder 18 av dem utenfor, så 103 er tilgjengelige på hele arket. I hvert utsnitt på 5 × 5 ser dere 16 kjente verdier.
- EV3 sjekker lyset fem ganger per stopp, i alt 605 ganger. Brick Studio registrerer hvert 25. ms. Python sjekker de tre siste stabile målingene i hvert målevindu og bruker den siste. Lyset kan variere med høyst fire prosentpoeng. Mangler et punkt, sjekk nullstilling, stopp og mating.

Med `egne=False` bruker dere et simulert rutenett. Her er ett trinn +32° på B og −21° på C, uten robotens statusfelt. På skanneren skal begge motorene vise omtrent +102° per 10 mm ved testen i Port View. Skriv på figurene hvilke målinger som er simulerte.

</details>

## Uke 4 · Ligger kanten på samme sted begge gangene?

**Finn ut hvor godt de to skanningene stemmer overens før dere fyller hullene.** Hvis arket har flyttet seg litt, kan en lys rute havne på den mørke siden av kanten. Da vil to målinger av samme rute kunne bli svært ulike.

### Finn de to rammene

Hvert utsnitt består av fem rader og fem kolonner. De 16 punktene langs ytterkanten utgjør **randen**. Innenfor ligger et hull på tre ganger tre punkter. Begge utsnittene går fra rad 3 til rad 7 på arket.

| Utsnitt | Kolonner på arket | Skjult i rad 4–6 |
| --- | --- | --- |
| `venstre = 0` · jevn overgang | 0–4 | Kolonne 1–3 |
| `venstre = 6` · skarp kant | 6–10 | Kolonne 7–9 |

Målehodet leser annenhver rad motsatt vei. Programmet ordner kolonnene etter sted på arket.

### Tegn det dere faktisk kjenner

Eksemplet har to skanninger av [det samme bildet](ark/bilderekonstruksjon.pdf).

::: {#python-4 .ukekode prosjekt="bilderekonstruksjon" program="uke4"}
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

::: {#python-5 .ukekode prosjekt="bilderekonstruksjon" program="uke5"}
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

Behold `forsok`, `venstre` og antall steg fra rekonstruksjonen. Sett `kontroll = True` for å hente de skjulte punktene fra samme skanning. Legg originalen, rekonstruksjonen og avvikskartet ved siden av hverandre.

::: {#python-6 .ukekode prosjekt="bilderekonstruksjon" program="uke6"}
:::

Avviket i hver rute er målt minus anslått verdi. Hvor ble bildet for lyst, og hvor ble det for mørkt? Lå den største feilen der dere hadde satt merket?

### Sammenlign feltene og skanningene

Bruk de ni avvikene i utskriften. Summer absoluttverdiene og del på ni. Hvorfor bør dere utelate de 16 randpunktene? Før opp gjennomsnittlig absolutt avvik i prosentpoeng for begge feltene.

Gjenta med den andre skanningen og samme regel for når dere stopper. Sammenlign avvikskartene med skissene fra uke 4. Hvilke feil går igjen, og hvilke kan skyldes forskjeller mellom skanningene?

**Vil dere prøve på et høydekart?** Skjul en topp, for eksempel i et kart fra [Fjellkartlegging](fjellkartlegging.md). Hva skjer hvis alle verdiene på randen er lavere enn toppen?

## Vis fram bildene

Si om målingene er egne eller simulerte. Vis begge bildeparene. Bruk anslagene, kontrollmålingene og avvikskartene til å forklare hvilke detaljer dere klarte å gjenskape.

**Til hver enkelt** · Hvordan kan siste oppdatering være liten selv om bildet er feil?

<details>
<summary>Om modellen og bildekilder</summary>

Bygger på [Javier O. Cordero Pérez og University of Puerto Rico at Arecibo](https://javiercordero.info/software/ev3-image-scanner/). Tilpasset og tegnet av Andrey Chesnokov, Brick Studio · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [LDraw-deler og lisenser](https://github.com/aacchhee/ev3-models/blob/main/ldraw/AUTHORS.md).

</details>
