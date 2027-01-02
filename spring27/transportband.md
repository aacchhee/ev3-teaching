# Transportbånd

**Sensor 3 har nettopp sett et grått felt på et ark som glir forbi. Når kommer feltet til sensor 4, og hvor lenge vil det være synlig der?**

En LEGO-maskin trekker et papirark forbi to lyssensorer med jevn fart. Sensorene har navn etter inngangene de er koblet til, 3 og 4. Det sensor 3 ser nå, ser sensor 4 litt senere. Dere skal bruke målingene fra sensor 3 til å forutsi hele kurven fra sensor 4.

::: {.nett}
[Velg prosjekt](valg.md) · [Transportbåndet](utstyr/skanner.md) · [Mønster](ark/transportband.pdf)
:::

![To faste lysmålere over samme spor på arket mellom føringene](bilder/mating.png)
*Arket passerer først sensor 3 og deretter sensor 4. Avstanden mellom lysflekkene bestemmer hvor langt mønsteret må flytte seg.*

## Før dere begynner

**Målingen.** Sensorene måler hvor mye lys papiret sender tilbake. Vi regner det om til **mørkhet**, der 0 er hvitt papir og 1 er svart. Arket har to svarte merker med 30 mm mellom midtpunktene. Går det 1,0 s fra det ene til det andre passerer sensor 3, er farten 30 mm/s. Med 72 mm mellom sensorene bruker mønsteret da 72/30 = 2,4 s på veien til sensor 4.

**Matematikken.** Mørkheten $u(x,t)$ avhenger av både sted og tid. Et mønster som flytter seg med farten $c$ uten å endre form, oppfyller **transportligningen**

$$
u_t+cu_x=0.
$$

Den kan vi løse på to måter. Vi kan forskyve hele kurven i tid, slik vi gjorde med de 2,4 sekundene. Vi kan også dele veien i små ruter og regne ett lite tidssteg om gangen, der hver rute får en del av verdien fra naboen bak. Det er slik dataprogrammer regner når farten ikke er den samme overalt. Vil de to måtene gi toppen samme form?

| Uke | Spørsmål | Matematikk |
| ---- | ----------- | ------------ |
| 7 | Hvor fort beveger papiret seg? | Fart fra to merker |
| 8 | Når kommer toppen, og hvilken form har den? | Karakteristikker og oppstrømsmetoden |
| 9 | Hva så den andre sensoren? | Avvik mellom modell og måling |

## Kom i gang

::: {.nett}
Alt skjer her på siden. Klikk i et kodevindu og trykk **Shift + Enter**. Eksempelmålinger ligger klare, så dere kan gå rett til uka dere jobber med.

Vil dere heller jobbe på egen maskin? [Last ned hele prosjektet](pakker/transportband.zip). Der ligger de samme oppgavene som Jupyter-notatbok og som vanlige Python-filer.
:::
::: {.maskin}
Klikk i en kodecelle og trykk **Shift + Enter**. Eksempelmålinger følger med, så dere kan gå rett til uka dere jobber med.
:::

### Egne målinger {#opptak}

Vent med dette til transportbåndet er klart.

1. **Bygg** [transportbåndet](https://aacchhee.github.io/brickstudio/?view=guides&robot=paper-conveyor&lang=nb) og gjør [sjekkene før første ark](utstyr/skanner.md). Skriv ut [mønsteret](ark/transportband.pdf) i 100 %.
2. **Mål på båndet.** Mål avstanden mellom de to lysflekkene langs sporet. Les av reflektert lys på samme svarte og hvite felt med begge sensorene i [Port View](data.md#port-view) på EV3.
3. **Ta opp ved to hastigheter.** Åpne [robotprogrammet](robot/transportband.py) i Brick Studio og la `fart = 10` stå. Sjekk at `tillegg` har verdien dere fant under innmatingen. Velg **Registrer data** og så **Kjør kode og registrer**. Trykk og slipp midtknappen innen 8 s. Ved `50 mm? Hoyre` skal begge bakhjørnene være innen 1 mm fra merkene. Trykk og slipp høyre knapp innen 10 s hvis begge treffer, ellers **Tilbake**. Kall opptaket `A` og velg [**Send til prosjektet**]{.nett}[**Lagre CSV**. Legg fila i mappa `opptak`]{.maskin}. Legg inn samme ark på nytt, sett `fart = 20` og kall det neste opptaket `B`. Vent med å se på sensor 4 til uke 9.
4. **Skriv inn målene.** Fyll inn avstanden i mm og lyset på svart og hvitt for hver sensor. Bytt `egne=False` til `egne=True` og kjør cellen. Nå bruker alle ukene målingene deres.

::: {#egne .ukekode prosjekt="transportband" program="maalinger"}
:::

<details>
<summary>Hvis et opptak ikke vil være med</summary>

- Behold hele opptaket. De to siste målingene skal ha `v_godkjent = 1`.
- I uke 9 sjekker dere at begge sporene viser to svarte merker, et grått felt og hvitt papir til slutt.
- Ved ujevn mating legger dere inn arket på nytt og tar et nytt opptak.

Med `egne=False` bruker dere simulerte spor ved 40 og 60 mm/s med en annen motorskalering og uten robotens statusfelt. Bruk dem til å prøve regnemetoden. På roboten skal `fart` fortsatt være 10 for A og 20 for B. Skriv på figurene hvilke målinger som er simulerte.

</details>

## Uke 7 · Hvor fort beveger papiret seg?

**Finn én fart for hvert opptak fra sensor 3.** Dere kjenner avstanden mellom to merker på arket. Det dere mangler, er tiden det tar før det neste merket passerer samme sensor.

### Hvorfor blir svart en topp?

Sensoren måler reflektert lys. Vi regner om avlesningen $R$ til mørkhet $u$ ved hjelp av målingene på hvitt papir $W$ og svart papir $S$.

$$
u=\frac{W-R}{W-S}.
$$

Prøv for hånd med $W=70$, $S=10$ og $R=25$. Hva får dere når avlesningen er akkurat lik referansen for hvitt? Og for svart? Utskriften viser avlesningene på svart og hvitt for sensor 3. Hvilken $R$ svarer til $u=0{,}5$ på grafen?

Start med `forsok = "A"`. Begge sensorene ligger i samme opptak. Den første grafen viser bare sensor 3.

::: {#python-7 .ukekode prosjekt="transportband" program="uke7"}
:::

Finn de to høye toppene som svarer til de svarte merkene på [arket](ark/transportband.pdf). Til høyre for dem ligger en lavere topp. Den kommer fra gråfeltet dere skal følge videre.

### Bruk de to svarte merkene som stoppeklokke

Sentrene ligger 196 og 226 mm fra forkanten. Les av tidene $t_1$ og $t_2$ midt på hver sin svarte topp. Regn ut farten i mm/s.

$$
c=\frac{30}{t_2-t_1}.
$$

Programmet finner midten av hvert merke ved å ta gjennomsnittet av tidene der mørkheten er over 0,9. Sammenlign med tidene dere leste av. Hvis dere trenger en annen `merkegrense`, begrunn den og sjekk at dere fortsatt finner to grupper med minst tre målinger i hver.

### Bytt fart, behold avstanden

Kjør også med `forsok = "B"`. Hva endrer seg i avstanden **i tid** mellom toppene? Finn sensoravstanden $L$ i utskriften eller i kolonnen `avstand_mm`. Pass på at dere bruker riktig avstand til hvert regnestykke.

**Ta vare på** kalibreringen, begge referansetidene og farten for hvert forsøk, sammen med $L$ i mm. Neste uke trenger dere forholdet mellom $L$ og $c$.

## Uke 8 · To måter å forutsi den samme toppen på

**Anslå når den grå toppen kommer, hvor mørk den blir og hvor lenge den varer.** Bruk begge hastighetene. La målingene fra sensor 4 ligge til dere har valgt hvilket anslag dere tror mest på.

### Første metode · flytt hele profilen

Fra «Karakteristikker» i PDE vet dere at $u_t+cu_x=0$ flytter en profil mot høyre når $c>0$. Med fart 20 mm/s og avstand 50 mm tar reisen 2,5 s. Et signal som kom ved 4 s, ventes da ved 6,5 s.

Gjør et tilsvarende regnestykke for toppen **etter** de svarte merkene. For å anslå mørkheten ved sensor 4 ved tid $t$ leser dere av kurven fra sensor 3 ved $t-L/c$. Hvorfor trekker dere fra reisetiden her, mens dere la den til da dere fant tidspunktet for toppen?

### Andre metode · flytt signalet fra nabo til nabo

Bruk «Oppstrømsmetoden og to målere» i PDE. Del $L$ i $n$ intervaller med lengde $\Delta x=L/n$. Couranttallet $\nu=c\Delta t/\Delta x$ forteller hvor stor del av ett intervall mønsteret flytter seg på ett tidssteg.

Start med hvitt papir mellom sensorene. Ved hvert tidssteg settes venstre endeverdi lik profilen fra sensor 3. For resten av punktene brukes verdiene fra forrige rad.

$$
u_i^{k+1}=(1-\nu)u_i^k+\nu u_{i-1}^k,
\qquad 0<\nu\leq 1.
$$

Med $\nu=0{,}4$, verdi 0,2 i punktet og 0,7 hos venstre nabo blir neste verdi 0,4. Regn ett steg med deres eget $\nu$. Bruk utskriften til å sjekke Couranttallet.

::: {#python-8 .ukekode prosjekt="transportband" program="uke8"}
:::

Finn linjen med `ny[1:]`. Her er `u[1:]` alle punktene unntatt det første, og `u[:-1]` de tilhørende venstre naboene. Hvilken vekt får hver av dem?

### Hvordan måler dere formen?

Velg én felles `breddegrense`, for eksempel `breddegrense = 0.35`. Den vannrette prikkede linjen viser grensen. Bruk bare gråfeltet. Fra første tid over grensen ved 0,7 s til siste tid over grensen ved 1,1 s blir bredden 0,4 s. Hvor presist kan dere lese av disse tidene?

Lag en tabell med én rad per fart og metode. Sjekk avlesningene mot utskriften.

| Størrelse | Hva dere leser av |
| --- | --- |
| Tid ved toppen (s) | Tidspunktet for størst mørkhet i gråfeltet |
| Høyde | Mørkheten ved toppen, uten enhet |
| Bredde (s) | Siste tid over grensen minus første tid over grensen |

La radene for sensor 4 stå tomme. Halver så `dt` fra 0.0125 til 0.00625. Sensorenes måletider og $\Delta x$ ligger fast. Sjekk $\nu$ for hver fart og lagre tabellen for begge tidsstegene.

**Før kontrollen** velger dere hvilket tidssteg dere tror vil gi minst feil i høyden ved toppen. Begrunn valget med det dere ser i de to beregningene.

## Uke 9 · Hva så den andre sensoren?

**Finn ut hvilken metode som traff best på tid, og hvilken som traff best på form.** En kurve kan ha toppen på riktig sted selv om den er blitt for lav eller bred.

### Fyll inn de tomme radene

Sett `kontroll = True` for å vise sensor 4. Kjør med både `forsok = "A"` og `forsok = "B"`. Bruk samme breddegrense som i uke 8. Hvis en topp ikke når grensen, oppgi at bredden ikke kan måles ved denne grensen.

::: {#python-9 .ukekode prosjekt="transportband" program="uke9"}
:::

Regn ut målt minus beregnet for hver størrelse. Oppgi avvik i tid og bredde i sekunder. Mørkheten er uten enhet. Hvilke avvik endrer seg mest når farten endres?

### Kom utjevningen fra regningen eller fra arket?

Legg de to beregningene med ulikt tidssteg fra **samme opptak** ved siden av hverandre. Papiret har beveget seg på nøyaktig samme måte i begge. Hvilke forskjeller kan dere derfor knytte til beregningen? Hva må dere fortsatt vite om papirfarten for å forklare avviket fra målingen?

**Vil dere prøve et finere gitter?** Doble $n$ og velg nytt tidssteg med samme $\nu$. Hva skjer med bredden?

## Vis fram reisen mellom sensorene

Si om målingene er egne eller simulerte. Vis avlesningene på svart og hvitt. Bruk profilen med begge anslagene, kontrollmålingen og avvikene ved de to hastighetene til å forklare hvilken metode dere ville valgt.

**Til hver enkelt** · Hvorfor bruker dere venstre nabo? Hva kan to referansemerker fortelle om farten mellom dem?

<details>
<summary>Om modellen og bildekilder</summary>

Bygger på [Javier O. Cordero Pérez og University of Puerto Rico at Arecibo](https://javiercordero.info/software/ev3-image-scanner/). Tilpasset og tegnet av Andrey Chesnokov, Brick Studio · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [LDraw-deler og lisenser](https://github.com/aacchhee/ev3-models/blob/main/ldraw/AUTHORS.md).

</details>
