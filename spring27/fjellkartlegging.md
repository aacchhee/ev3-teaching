# Fjellkartlegging

**En i turfølget vil helst unngå bratte motbakker. Hvilken sti til hytta vil dere anbefale?**

Dere har et trykt kart der lyse felt ligger høyt og mørke felt lavt. En LEGO-skanner leser kartet rute for rute, og dere gjør gråtonene om til høyder. To stier går til samme hytte. Etter tre uker skal dere kunne si hvilken av dem som har den slakeste brattbakken, og anslå høyden i et punkt vi har holdt skjult.

::: {.nett}
[Velg prosjekt](valg.md) · [Skanneren](utstyr/skanner.md) · [Kart og gråtrapp](ark/fjellkartlegging.pdf)
:::

![Bevegelig målehode på tvers av et rutet ark i skanneren](bilder/skanner.png)
*Målehodet leser én rad med gråtoner før valsene flytter arket til neste rad.*

## Før dere begynner

**Målingen.** Skanneren lyser på papiret og måler hvor mye lys som kommer tilbake, i prosent. På en **gråtrapp** kjenner vi høyden for fem felt. I eksemplet svarer 43 % til 200 m og 61 % til 300 m. En rute på 52 % ligger midt mellom og får høyden 250 m. Kartet har 11 rader og 11 kolonner. Fra én rute til den neste er det 1 cm på arket og 100 m i terrenget.

**Matematikken.** Høyden er en funksjon av to variabler, $H(x,y)$. Stiger bakken 20 m på 100 m vannrett, er stigningen 0,20 eller 20 %. Men stigningen avhenger av hvilken vei dere går. **Gradienten** består av stigningen i $x$-retning og stigningen i $y$-retning. Der bakken heller, peker gradienten i den bratteste retningen oppover. Fra de to tallene kan dere regne ut hvor bratt det er langs en sti, uansett hvilken vei den går.

| Uke | Spørsmål | Matematikk |
| ---- | ----------- | ------------ |
| 1 | Hvor høyt er et grått felt? | Flate og nivåkurver |
| 2 | Hvor ligger den bratteste motbakken? | Gradient og retningsderivert |
| 3 | Hvor høyt ligger det skjulte punktet? | Tangentplan |

## Kom i gang

::: {.nett}
Alt skjer her på siden. Klikk i et kodevindu og trykk **Shift + Enter**. Eksempelmålinger ligger klare, så dere kan gå rett til uka dere jobber med.

Vil dere heller jobbe på egen maskin? [Last ned hele prosjektet](pakker/fjellkartlegging.zip). Der ligger de samme oppgavene som Jupyter-notatbok og som vanlige Python-filer.
:::
::: {.maskin}
Klikk i en kodecelle og trykk **Shift + Enter**. Eksempelmålinger følger med, så dere kan gå rett til uka dere jobber med.
:::

### Egne målinger {#opptak}

Vent med dette til skanneren er klar.

1. **Bygg** [papirskanneren](https://aacchhee.github.io/brickstudio/?view=guides&robot=paper-scanner&lang=nb) og gjør [sjekkene før første ark](utstyr/skanner.md). Skriv ut [kartet og gråtrappa](ark/fjellkartlegging.pdf) i 100 %.
2. **Mål gråtrappa.** Legg en løs kopi under sensor 3 i samme høyde som under skanningen. Les av reflektert lys i de fem feltene i [Port View](data.md#port-view) på EV3.
3. **Skann kartet.** Åpne [robotprogrammet](robot/fjellkartlegging.py) i Brick Studio. Sjekk at `tillegg` har verdien dere fant under innmatingen. Velg **Registrer data** og så **Kjør kode og registrer**. Trykk og slipp midtknappen innen 8 s. Ved `50 mm? Hoyre` skal begge bakhjørnene være innen 1 mm fra merkene. Trykk og slipp høyre knapp innen 10 s hvis begge treffer, ellers **Tilbake**. Det tar inntil fem minutter. Stans ved skjev mating, fastkjøring eller strekk i kabelen. Kall opptaket `kart` og velg [**Send til prosjektet**]{.nett}[**Lagre CSV**. Legg fila i mappa `opptak`]{.maskin}.
4. **Skriv inn målene.** Fyll inn de fem lysverdiene fra gråtrappa, i rekkefølge fra 0 til 400 m. Bytt `egne=False` til `egne=True` og kjør cellen. Nå bruker alle ukene målingene deres.

::: {#egne .ukekode prosjekt="fjellkartlegging" program="maalinger"}
:::

<details>
<summary>Hvis skanningen ikke vil være med</summary>

- Skanneren stopper 121 steder. Programmet legger tre av dem til side, så dere får 118 høyder i kartet.
- EV3 sjekker lyset fem ganger per stopp, i alt 605 ganger. Brick Studio registrerer hvert 25. ms. Python sjekker de tre siste stabile målingene i hvert målevindu og bruker den siste. Lyset kan variere med høyst fire prosentpoeng. Mangler et punkt, sjekk nullstilling, stopp og mating.
- Alle feltene på kartet må ligge mellom den mørkeste og den lyseste verdien på gråtrappa. Mål gråtrappa på nytt hvis programmet sier noe annet.

Med `egne=False` bruker dere et simulert rutenett. Her er ett trinn +32° på B og −21° på C, uten robotens statusfelt. På skanneren skal begge motorene vise omtrent +102° per 10 mm ved testen i Port View. Skriv på figurene hvilke målinger som er simulerte.

</details>

## Uke 1 · Fra gråtone til høyde

**Målet er et kart dere kan lese i meter.** Velg én rute og følg den hele veien fra lysmåling til punkt på kartet. Da kan dere også forklare hva programmet har gjort mellom målepunktene.

### Hvor høyt er et grått felt?

På gråtrappa kjenner dere både lysmålingen og høyden for fem felt. Her er feltene i eksemplet.

| Høyde | 0 m | 100 m | 200 m | 300 m | 400 m |
| --- | ---: | ---: | ---: | ---: | ---: |
| Lys | 6 % | 24 % | 43 % | 61 % | 80 % |

For en lysmåling mellom to felt antar vi at høyden øker jevnt fra det ene til det andre.

Tenk for eksempel at 10 og 30 % svarer til 0 og 100 m. Da er 15 % en firedel av veien fra 10 til 30 %, og høyden blir 25 m.

Prøv selv med rute (2,2) på kartet. I eksemplet måler sensoren 29 % der. Hvilke to felt på gråtrappa trenger dere for å regne ut høyden?

### Fra arket til figuren

Et tallpar $(i,j)$ angir **kolonne først, så rad**. Én centimeter på arket svarer til 100 m i terrenget. Punktet ligger derfor ved $x=100i$ og $y=100j$ meter. Pass på at rad 0 ligger øverst på arket og nederst i figuren.

Programmet leser opptaket av hele arket og holder tre punkter utenfor beregningene. I Python skriver vi raden først i `kart[rad, kolonne]`.

::: {#python-1 .ukekode prosjekt="fjellkartlegging" program="uke1"}
:::

Finn først hytta på kartet med stiene A og B. Se så på landskapet i den andre figuren. Hvor på hver sti tror dere det blir tyngst å gå? Sett et merke på kartet før dere begynner å regne.

1. Sammenlign høyden i utskriften med svaret deres. Øk `kolonne` fra 2 til 3 og la `rad` stå på 2. Hvor langt og i hvilken retning har dere flyttet dere på kartet?
2. Finn de svarte kryssene ved (3,7), (4,8) og (2,9). Hvis et slikt punkt er med i utskriften, står det `nan` der.
3. Bytt fra `nivaaer = 9` til `nivaaer = 5`. På hvilket kart er det lettest å se hvor en sti krysser mange høydekurver på kort avstand?

**Ta vare på** flaten og kartet med den inndelingen dere foretrekker. Bruk «Målinger og anvendelser» i Felles til å forklare hvilke høyder dere har målt, og hva dere antar når dere tegner en sammenhengende flate.

## Uke 2 · Hvor ligger den bratteste motbakken?

**Denne uka skal dere velge sti.** En høydeforskjell på 10 m merkes bedre på en kort bakke enn på en lang. For hvert delstykke trenger dere derfor både høydeendring og vannrett lengde.

### Regn på det første steget

Begge stiene starter i (1,1) og ender i (9,9). Les de fire naboene til midtpunktet som i [regneeksemplet](tangent.md). Kolonnene går mot høyre, og i utskriften øker radnummeret nedover.

::: {#python-2 .ukekode prosjekt="fjellkartlegging" program="uke2"}
:::

Hvor mange meter er det fra venstre til høyre nabo? Bruk den avstanden til å anslå stigningen $g_x$. Finn $g_y$ på samme måte fra radene på hver side. Sammenlign gradienten deres med utskriften.

### Følg stien i riktig retning

Fjern `#` og mellomrommet foran `vis_stier(kart)` og kjør på nytt. Hver linje viser starten på et delstykke, steget $(a,b)$ i meter, gradienten der dere starter, og høydeforskjellen til neste punkt. Bruk kalkulator eller regneark til å finne stigningen i prosent i starten av hvert delstykke.

$$
\text{Stigning i prosent}\approx 100\,\frac{g_x a+g_y b}{\sqrt{a^2+b^2}}.
$$

Før dere fyller ut hele tabellen, prøv et steg mot høyre og et like langt steg langs begge akser samtidig. Hvorfor blir brøken $g_x$ i det første tilfellet og $(g_x+g_y)/\sqrt{2}$ i det andre?

### Hvilken sti vil dere anbefale?

Behold fortegnene og merk den største **positive** stigningen på hver sti. Lå bakkene der dere satte merkene på kartet?

For de to bakkene, finn også gjennomsnittlig stigning i prosent fra høydeforskjellen i utskriften og den vannrette lengden. Sammenlign med anslaget i starten av bakken. Kan det finnes en enda brattere kneik mellom to målepunkter?

**Lagre stigningstabellen** og bruk de to bakkene til å begrunne stivalget på kartet.

## Uke 3 · Hvor høyt ligger det skjulte punktet?

**Prøv hvor godt terrenget rundt ett punkt beskriver terrenget et stykke unna.** Nå trenger dere en høyde i meter. I uke 2 delte dere på lengden for å finne stigning per meter. Hva trenger dere av det samme regnestykket denne gangen?

### Skriv ned anslaget før dere ser høyden

Punktet (2,6) ligger i midten av utskriften. Bruk høyden i midten og de fire naboene til å lage et [tangentplan](tangent.md). Dere vil fram til (3,7). Regn først om flyttingen $(h,k)$ fra ruter til meter.

::: {#python-3 .ukekode prosjekt="fjellkartlegging" program="uke3"}
:::

$$
H_{\text{anslag}}=H_{\text{start}}+g_x h+g_y k.
$$

Skriv ned anslaget i meter. Vil dere også prøve et punkt lenger unna, bruk **samme plan** til å anslå høyden i (4,8) nå. Hvordan tror dere avviket vil endre seg?

### Sammenlign tre høyder

Sett først nå `kontroll = True` og les av kontrollmålingen. Finn også den opprinnelige høyden før kartet ble avrundet til gråtoner. I formelen under bruker dere **kolonne og rad for kontrollpunktet**, altså indeksene. På kalkulatoren er $e^x$ det samme som `exp(x)`.

$$
\begin{aligned}
H={}&80+9i+6j\\
&+160e^{-((i-5)^2+(j-4)^2)/6}\\
&+45e^{-((i-8)^2+(j-9)^2)/4}.
\end{aligned}
$$

Før de tre høydene ved siden av hverandre. Hvor langt bommet tangentplanet på kontrollmålingen? Hvor mye avviker hver av dem fra den opprinnelige høyden? Hvilken forskjell kan si noe om trykk og kalibrering?

Hvis et avvik blir null, sjekk tallene før avrunding og prøv et annet punkt før dere konkluderer.

## Vis fram stivalget

Vis kartet med stiene, si om høydene er egne eller simulerte, og vis de to avgjørende radene i stigningstabellen. Bruk anslaget, kontrollen og avvikene til å forklare hvor presist dere kan beskrive en bakke mellom målepunktene.

**Til hver enkelt** · Hvorfor må dere dele på en annen lengde når stien går på skrå?

<details>
<summary>Om modellen og bildekilder</summary>

Bygger på [Javier O. Cordero Pérez og University of Puerto Rico at Arecibo](https://javiercordero.info/software/ev3-image-scanner/). Tilpasset og tegnet av Andrey Chesnokov, Brick Studio · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [LDraw-deler og lisenser](https://github.com/aacchhee/ev3-models/blob/main/ldraw/AUTHORS.md).

</details>
