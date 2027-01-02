# Transportbånd

[Transportbånd i Brick Studio](https://aacchhee.github.io/brickstudio/?view=guides&robot=paper-conveyor&lang=nb)

**Sensor 3 har nettopp sett et grått felt på et ark som glir forbi. Når kommer feltet til sensor 4, og hvor lenge vil det være synlig der?**

En LEGO-maskin trekker et papirark forbi to lyssensorer med jevn fart. Sensorene har navn etter inngangene de er koblet til, 3 og 4. Det sensor 3 ser nå, ser sensor 4 litt senere. Dere skal bruke målingene fra sensor 3 til å forutsi hele kurven fra sensor 4.

[Velg prosjekt](valg.md) · [Papirmater og skisse](utstyr/skanner.md) · [Mønster](ark/transportband.pdf) · <a href="notatboker/transportband.ipynb" download>Jupyter-notatbok</a> · [Kjør og mål](data.md)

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

Hver uke har et eget kodevindu her på siden. Klikk i koden og trykk **Shift + Enter**. Dere kan gå rett til uka dere jobber med. Ta med egne valg fra forrige uke ved å skrive dem inn i det nye vinduet.

<details>
<summary>Egne opptak · to sensorer med felles klokke</summary>

Følg [skissen for papirmateren](utstyr/skanner.md). Koble fra B og lås vogna. Sjekk at begge sensorene leser samme spor i samme høyde. Mål avstanden mellom lysflekkene langs sporet og skriv den i `avstand_mm`.

**Kalibrer sensorene hver for seg**

Mål samme svarte og hvite felt med begge sensorene. I `kalibrering` skriver dere to par (svart, hvitt), først for 3 og så for 4.

**Ta ett opptak per fart**

Velg **Modellfiler** nederst i byggeveiledningen. Last ned [C1.py](https://github.com/aacchhee/ev3-models/blob/main/robots/paper-conveyor/C1.py) med **Download raw file** og velg **Åpne kode** i Brick Studio. Hvis `godkjent` mangler, har dere en eldre versjon. Last ned programmet på nytt før opptak. Start med `fart = 10` for A. Legg inn samme ark på nytt og gjenta med `fart = 20` for B.

Velg **Kjør kode og registrer**. Ta med reflektert lys på 3 og 4, grader på C og variablene `fart`, `vei` og `godkjent`. Bruk 25 ms og 60 s uten hendelser. Kontroller at `v_godkjent` er 1 i minst de to siste radene. Ved feil eller manglende sluttfelt fra eldre opptak, behold fila og ta forsøket på nytt.

Velg **Oppdater → Lagre CSV** etter hver tur. Sett `kilde = "egen"` og legg begge navnene i `filer`. Bruk samme tidsnull for begge sensorene.

**Velg tidsvindu uten å røpe kontrollmålingen**

Programmet finner tidene fra `v_vei` etter at dere har bekreftet papirkanten. Det starter ved 6 mm og avslutter ved 102 mm for sensor 3 og ved 102 mm pluss sensoravstanden for 4. Det sjekker at begge sporene har to svarte merker, grått og hvitt igjen. Vent til uke 9 med å vise spor 4.

Vil dere velge selv, oppgi `vindu` med tre tider i sekunder fra samme fil. Bruk posisjonene over til å finne felles start, slutt for 3 og slutt for 4. Velg på nytt ved bytte av fart.

Arkkanten passerer sensorene til ulik tid. Behold samme klokke gjennom hele opptaket. Ved ujevn mating eller manglende sensor, bevar filene og fortsett med `kilde = "sim"`. Merk kilden.

</details>

## Uke 7 · Hvor fort beveger papiret seg?

**Finn én fart for hvert opptak fra sensor 3.** Dere kjenner avstanden mellom to merker på arket. Det dere mangler, er tiden det tar før det neste merket passerer samme sensor.

### Hvorfor blir svart en topp?

Sensoren måler reflektert lys. Vi regner om avlesningen $R$ til mørkhet $u$ ved hjelp av målingene på hvitt papir $W$ og svart papir $S$.

$$
u=\frac{W-R}{W-S}.
$$

Prøv for hånd med $W=70$, $S=10$ og $R=25$. Hva får dere når avlesningen er akkurat lik referansen for hvitt? Og for svart? Kontroller én rad i [tabellen for sensor 3](kode/sim_transportband.csv) mot grafen.

Start med `forsok = "A"`. Begge sensorene ligger i samme opptak. Den første grafen viser bare sensor 3.

::: {#python-7 .ukekode prosjekt="transportband"}
[Last ned transportband.py](kode/transportband.py){download="transportband.py"}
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

::: {#python-8 .ukekode prosjekt="transportband" program="papirflyt"}
[Last ned papirflyt.py](kode/papirflyt.py){download="papirflyt.py"}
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

Sett `kontroll = True` for å vise [sensor 4](kode/sim_transportband_kontroll.csv). Kjør med både `forsok = "A"` og `forsok = "B"`. Bruk samme breddegrense som i uke 8. Hvis en topp ikke når grensen, oppgi at bredden ikke kan måles ved denne grensen.

::: {#python-9 .ukekode prosjekt="transportband" program="utlop"}
[Last ned utlop.py](kode/utlop.py){download="utlop.py"}
:::

Regn ut målt minus beregnet for hver størrelse. Oppgi avvik i tid og bredde i sekunder. Mørkheten er uten enhet. Hvilke avvik endrer seg mest når farten endres?

### Kom utjevningen fra regningen eller fra arket?

Legg de to beregningene med ulikt tidssteg fra **samme opptak** ved siden av hverandre. Papiret har beveget seg på nøyaktig samme måte i begge. Hvilke forskjeller kan dere derfor knytte til beregningen? Hva må dere fortsatt vite om papirfarten for å forklare avviket fra målingen?

**Vil dere prøve et finere gitter?** Doble $n$ og velg nytt tidssteg med samme $\nu$. Hva skjer med bredden?

## Vis fram reisen mellom sensorene

Vis kilden og kalibreringen. Bruk profilen med begge anslagene, kontrollmålingen og avvikene ved de to hastighetene til å forklare hvilken metode dere ville valgt.

**Til hver enkelt** · Hvorfor bruker dere venstre nabo? Hva kan to referansemerker fortelle om farten mellom dem?

## Egne målinger {#opptak}

{{< include nett/_hjelp/transportband.md >}}

<details>
<summary>Om modellen og bildekilder</summary>

Bygger på [Javier O. Cordero Pérez og University of Puerto Rico at Arecibo](https://javiercordero.info/software/ev3-image-scanner/). Tilpasset og tegnet av Andrey Chesnokov, Brick Studio · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [LDraw-deler og lisenser](https://github.com/aacchhee/ev3-models/blob/main/ldraw/AUTHORS.md).

</details>
