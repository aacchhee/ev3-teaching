# IMAG2024 våren 2027 · prosjektplan

Her samler vi nye prosjektideer på grenen `spring27-dev`. [Versjon 1](g2024/IMAG2024.md) og [versjon 2](g2024-v2/README.md) ligger uendret som referanser.

## Forslag til semester

| Uker | Tema | Prosjekter til utprøving |
| --- | --- | --- |
| 1–3 | [Flervariabelanalyse](#flervariabelanalyse) | A1 Fjellkartlegging, A2 Lysfølger eller A3 Kjørelengde |
| 4–6 | [Stasjonære partielle differensialligninger og varmeledning](#stasjonære-partielle-differensialligninger-og-varmeledning) | B1a Merker og smuss, B1b Robotens fart eller B2 Bilderekonstruksjon |
| 7–9 | [Transport og bølger](#transport-og-bølger) | C1 Transportbånd eller C2 Bølgepuls og stående bølger |
| 10–14 | [Diskret matematikk](#diskret-matematikk) | D1 Sorteringskarusell eller D3 Ferje |

Vi har én hel matematikkdag i uka. I fellesdelen, PDE og diskret matematikk starter dagen med omtrent én time felles innføring. Resten av dagen arbeider gruppene med prosjektet. Studentene gjør vanlige øvingsoppgaver hjemme eller når de er ferdige med dagens prosjektarbeid.

Målet er to eller tre valgmuligheter per tema. Hvert prosjekt skal ha en illustrert byggeveiledning og en aktivitet hver uke. Først bygger gruppa og prøver måleutstyret. Så samler den data og regner på dem. Til slutt prøver den en forutsigelse og viser hva som skjedde. Grupper som deler utstyr, kan veksle mellom forsøk og analyse i puljer på to eller tre grupper.

Forprosjektet er en øvelse i muntlig presentasjon. Ved muntlig eksamen presenterer hver student to prosjekter.

## Flervariabelanalyse

I uke 1–3 velger gruppa mellom tre prosjekter. I alle tre undersøker den en funksjon av to variabler og prøver en forutsigelse mot egne målinger.

### A1 · Hvilken sti skal vi ta til hytta?

Bruk [skanneren fra B2](#forenklet-skanner-for-imag2024) til å lese et trykt høydekart i gråtoner. En kalibreringsstripe viser hvordan reflektert lys svarer til høyde i det modellerte terrenget. Stiene og hytta tegnes inn digitalt etter skanningen, slik at de ikke påvirker målingene.

| Uke | Arbeid |
| --- | --- |
| 1 | Kalibrer skanneren og skann kartet. Hold av noen målepunkter til kontroll. Tegn høydeflaten og nivåkurvene. |
| 2 | Sammenlign to oppgitte stier til hytta. Anslå gradienten og bruk den retningsderiverte langs hver sti til å finne de bratteste partiene. Hvilken sti har lavest maksimal stigning? |
| 3 | Bruk tangentplanet i et nabopunkt til å anslå høyden i et av kontrollpunktene. Sammenlign med målingen og med funksjonen som ble brukt til å lage kartet. |

Grupper som senere velger B2, kan bruke kartet og målingene på nytt. Skjul et område rundt en fjelltopp og deretter et fjellpass. Hvor godt klarer Laplaces ligning å gjenskape hvert av dem?

### A2 · Lysfølger

**A2.1 er valgt for første utprøving av lysfølgeren.** Vi har foreløpig en plan. Byggetid, bevegelsesområde og målekvalitet gjenstår å prøve med utstyret.

Kan en robot finne ut hvilken vei den bør snu seg for å få mer lys? En fast bordlampe spiller rollen som sola. EV3 måler relativ lysstyrke med fargesensoren i modus for omgivelseslys. Et solcellepanel og energisettet trengs ikke. Målingene sier ingenting direkte om elektrisk effekt.

#### A2.1 · Én sensor, to motorer

Bygg et lite stativ som kan svinge mot høyre og venstre og vippe opp og ned. Plasser sensoren nær skjæringspunktet mellom aksene. Da endres avstanden til lampa lite når sensoren snur seg. La EV3-klossen stå i ro og gi ledningene nok slakk i begge ytterstillinger.

| Uke | Hva gruppa gjør | Hva gruppa tar med videre |
| --- | --- | --- |
| 1 | Bygg etter bilder, velg nullstilling og la roboten sveipe langs én akse to ganger. | To kurver som viser hvor godt målingen kan gjentas. |
| 2 | La roboten skanne for eksempel 9 × 7 retninger. Stans i hver retning og logg begge vinklene og lysnivået. | En måletabell, en flate og et nivåkurvekart for $I(α, β)$, der α er svingvinkelen og β er helningsvinkelen. |
| 3 | Velg et indre punkt med en tydelig helning. Anslå de to partiellderiverte fra nabomålingene. Bruk gradienten til å foreslå en liten bevegelse. | En forutsigelse og en ny måling før og etter at roboten utfører bevegelsen. Sammenlign endringen med variasjonen fra uke 1. |

Bruk grader for begge aksene og regn om motorvinklene hvis det er tannhjulsutveksling. Ett begrunnet retningsvalg er nok. Roboten skal utføre hele skanningen selv.

#### Første prøve og byggeveiledning

1. **Prøv lyset først.** La én motor dreie sensoren forbi en fast lampe i vanlig romlys. Gjenta sveipet fra begge sider. Flytt lampa og se om toppen følger med. Hvis målingene ligger på maks eller kurven er nesten flat, prøv en annen avstand eller et kort rør av svart papir. Gå videre når toppområdet er synlig og endringen mellom retninger er større enn variasjonen ved gjentakelse.
2. **Bruk samme dreiefot som i D1.** Vi har valgt [Robot Arm H25](https://github.com/aacchhee/ev3-models/blob/45fb1bd780d7bfd1a4b10297f110a6495c602354/cad/education/geometry/models/robot-arm/BUILD.md) fra ett EV3 Education-sett 45544. Bygg dreiefoten etter trinn 1–78. Behold stopperen og trykksensoren for nullstilling i A2. Dreiefoten alene har 126 deler. Mål byggetiden når en gruppe prøver veiledningen.
3. **Tilpass løfteleddet.** Bruk løftemotoren fra trinn 79 og tannhjulene i trinn 110. Fest fargesensoren på en kort vippearm nær aksene. Del motorvinkelen på 3 for sving og på 5 for vipping. Foreløpige mål er ±60° sving og ±40° vipping. Sjekk klaring og kabelstrekk før grensene fastsettes. Lag en redigerbar [byggeplan med trinn](https://github.com/aacchhee/ev3-models/blob/main/STEP-PLANS.md) og tegn modellen med bibliotekets LDraw-verktøy.
4. **Prøv veiledningen.** Bruk [kontrollverktøyene](https://github.com/aacchhee/ev3-models/tree/main/tools/routine-check) for forbindelser, kollisjoner, monteringsrekkefølge og antall deler. La deretter en ny gruppe bygge etter bildene og gjenta skanningen med begge aksene. Kontroller slark, nullstilling og at en flyttet lampe gir en tilsvarende forskyvning på kartet.

#### To andre utforminger av lysfølgeren

- **A2.2 · Fire sensorer rundt et skyggekors.** Sammenlign lysnivåene på høyre og venstre side og oppe og nede. Kan roboten følge en lampe i bevegelse? Sammenlign retningen fra disse forskjellene med gradienten fra en skanning. De fire sensorene må kalibreres mot hverandre og opptar alle inngangene. Sjekk støtte for NXT-lyssensorene før denne varianten velges.
- **A2.3 · Ombygd H25.** Behold fargesensoren som finner løfteleddets nullstilling. Lån en ekstra fargesensor og fest den på en bjelke som vipper med leddet, nær dreieaksen. Undersøk hvor mye avstand og retning endres under bevegelsen. Denne varianten kan brukes til en tidlig måleprøve hvis en H25 allerede er bygd.

[Laboratorieoppgaven fra Politecnico di Milano](https://colombo.faculty.polimi.it/EV3/LabSessions.pdf) viser prinsippet med én akse og en lyssensor som modell for et solcellepanel.

### A3 · Hvor langt kjører roboten?

Bygg en tohjulsrobot med ultralydsensoren vendt bakover mot en bred vegg. Bruk [kjørebasen](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/BUILD.md) og [skissen i oppdraget om hjulspinn](g2024/ingmat2/_includes/robot/g2024/01-slip/01-lab.md). Roboten kjører rett bort fra veggen. Undersøk kjørelengden $s(p,t)$ som funksjon av motorpådraget $p$ og kjøretiden $t$.

| Uke | Arbeid |
| --- | --- |
| 1 | Velg flere pådrag og kjøretider. Start fra samme merke hver gang. Logg hjulvinklene og avstanden til veggen før og etter hver tur. Kontroller sluttposisjonen med målebånd og gjenta noen turer. |
| 2 | Tegn flaten og to snitt gjennom ett målepunkt. Anslå de partiellderiverte. Hva endrer kjørelengden mest, fem prosentpoeng mer pådrag eller 0,1 sekund lengre kjøretid? |
| 3 | Bruk tangentplanet til å forutsi kjørelengden for en ny kombinasjon nær målepunktet. Kjør forsøket og sammenlign feilen med variasjonen mellom gjentatte turer. |

Bruk samme stoppmåte hver gang og registrer pådrag og kjøretid sammen med målingene. Hvis hjulene og ultralyden gir ulike svar, kan gruppa undersøke hjulspinn og forsinkelse i sensoren. Hovedforsøket fungerer også når målingene stemmer godt overens.

## Stasjonære partielle differensialligninger og varmeledning

I uke 4–6 skal gruppene kunne kontrollere en forutsigelse mot egne målinger som de har holdt utenfor beregningen. Vi planlegger ferdig kode for datainnsamling og en Python-mal for figurene.

### Felles metode for B1a og B1b

Hver gruppe kan samle alle målingene selv med én [Robot Educator fra 45544](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/BUILD.md). Begge prosjektene bruker [varmeligningen til å glatte måledata](https://links.uwaterloo.ca/amath353docs/set10.pdf). B2 bruker Laplaces ligning til å beregne verdier som mangler.

Vi bruker samme Python-mal for B1a og B1b. Legg målingene på et jevnt gitter med avstand $h$. I B1a er gitteret langs papirstripa, i B1b langs tidsaksen i opptaket. Start med måleserien og løs $u_\tau=\kappa u_{xx}$. Her angir $\tau$ hvor lenge vi glatter signalet. Klokka på roboten måler kjøretiden.

Regn ut ett Euler-steg for hånd og fyll inn samme regel i malen. Med venstre nabo $V$, midtverdi $M$ og høyre nabo $H$ fra forrige steg får vi

$$
M_{\text{ny}}=M+r(V-2M+H),\qquad r=\frac{\kappa\Delta\tau}{h^2}.
$$

Hold endeverdiene faste og vurder den midtre delen av signalet. Start med $r=0{,}25$. Undersøk stabilitetsgrensen $r\leq 1/2$ på en kort prøveserie. For å anslå tidsstegfeilen halverer vi $\Delta\tau$ og dobler antall steg. For å undersøke hvor mye glatting som hjelper, holder vi steglengden fast og varierer antall steg.

### B1a · Klarer roboten å skille merker fra smuss?

| Uke | Arbeid |
| --- | --- |
| 4 | Monter [fargesensoren vendt ned](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/color-down/BUILD.md). Kjør rett over brede, mørke merker på hvitt papir. Logg reflektert lys og hjulvinkler. Gjenta fra samme startmerke etter å ha tegnet inn smale streker og prikker. |
| 5 | Glatt signalet med Euler-metoden. Velg en terskel mellom svart og hvitt. Sammenlign antall og plassering av registrerte merker med den rene stripa. Når forsvinner smusset? Når smelter to merker sammen? |
| 6 | Velg terskel og antall steg før en ny prøve. Forutsi hvilke merker roboten vil skille. Kjør over en ny stripe og kontroller mot en ren utgave. Tell både falske treff og tapte merker. |

### B1b · Hvor fort kjører roboten?

| Uke | Arbeid |
| --- | --- |
| 4 | Bruk kjørebasen fra A3 med [ultralydsensoren foran](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/ultrasonic/BUILD.md). La roboten rygge rett fra en bred vegg med fri bane bak seg. Bytt fart og stopp. Logg tid, avstand og begge hjulvinklene gjennom hele turen. Hold av én tur til kontroll. |
| 5 | Beregn fart fra endring i avstand delt på tid, både før og etter glatting av avstanden. Sammenlign med farten fra hjulenes omdreininger over de samme tidsintervallene. Hjulspinn kan påvirke sammenligningen. |
| 6 | Forutsi hvor mye glatting som gir minst gjennomsnittlig absolutt avvik fra hjulmålingene på kontrollturen. Prøv valget mot rådata og sterkere glatting. Vis hva som skjer ved fartsendringer og bremsing. |

### B2 · Kan vi rekonstruere et skadet bilde?

La EV3 skanne et trykt gråtonebilde. Skjul et lite felt i måletabellen i Python og spar originalverdiene til kontrollen. Da sammenligner vi de samme bildepunktene selv om papiret kan gli litt mellom to skanninger.

| Uke | Arbeid |
| --- | --- |
| 4 | Bruk skanneren fra A1 eller bygg den etter veiledningen. Prøv et ark med svarte, hvite og grå felt. Skann samme ark to ganger og sjekk om kantene havner på samme sted. Lagre reflektert lys som en tabell med én rad per skannelinje. |
| 5 | Start med et utsnitt på 5 × 5 punkter. Behold de 16 verdiene langs kanten og skjul de 9 i midten. Regn ut ett nabogjennomsnitt for hånd og fyll inn samme regneoperasjon i en ferdig løkke. Hold kanten fast mens de indre verdiene oppdateres. |
| 6 | Sammenlign rekonstruksjonen med de skjulte målingene. Vis originalen, rekonstruksjonen og avviket. Prøv både en jevn overgang og en skarp kant. Hvilken informasjon går tapt? |

Laplaces ligning er en modell for hvordan vi fyller hullet i bildet. Sensoren måler reflektert lys fra papiret.

#### Byggeveiledning for originalen

[Javier O. Cordero Pérez og University of Puerto Rico at Arecibo](https://javiercordero.info/software/ev3-image-scanner/) har dokumentert en EV3-skanner med 44 × 32 bildepunkter. Ifølge [prosjektbeskrivelsen](https://github.com/Cuperino/LEGO-EV3-Image-Scanner) bruker den ett EV3 Education-sett og ett ekstra stort hjul. Én motor flytter fargesensoren langs en skinne, og en annen mater papiret fram.

[Hele bildeserien](https://github.com/Cuperino/LEGO-EV3-Image-Scanner/tree/master/Instructions) · [1. Fundament](https://github.com/Cuperino/LEGO-EV3-Image-Scanner/tree/master/Instructions/1.%20Base) · [2. Sider og bakstykke](https://github.com/Cuperino/LEGO-EV3-Image-Scanner/tree/master/Instructions/2.%20Sides%20and%20back) · [3. Sensorer](https://github.com/Cuperino/LEGO-EV3-Image-Scanner/tree/master/Instructions/3.%20Sensors) · [4. Kabler](https://github.com/Cuperino/LEGO-EV3-Image-Scanner/tree/master/Instructions/4.%20Cables) · [5. Ferdig modell](https://github.com/Cuperino/LEGO-EV3-Image-Scanner/tree/master/Instructions/5.%20Final%20result) · [Bildelisens CC BY 4.0](https://github.com/Cuperino/LEGO-EV3-Image-Scanner/blob/master/Instructions/LICENSE)

#### Forenklet skanner for IMAG2024

**Vi har valgt skanneren til Cordero Pérez for A1 og B2.** Behold rammen, papirmatingen og sensorvogna fra originalen. La én skanner stå ferdigbygd gjennom begge modulene. Sjekk om papirføringen må tilpasses fra amerikansk Letter til A4. Start med 11 × 11 målepunkter med ca. 10–12 mm mellomrom og én trykksensor for nullstilling. Kontroller at sensoren holder jevn høyde. Hvis kabelen vipper vogna, lån deler fra et ekstra 45544-sett til en parallell skinne.

Før utprøving i gruppene trenger vi en egen illustrert veiledning med deleliste for denne varianten. Kontroller at papiret går rett, at kabelen følger vogna fritt og at målingene kommer i riktig rekkefølge i CSV-filen. Utvid eventuelt til 15 × 15 punkter når den første skanningen kan gjentas.

## Transport og bølger

I uke 7–9 velger gruppene mellom **C1 transportbånd** og **C2 bølgepuls og stående bølger**. De to bølgeforsøkene deler én rigg og én presentasjon. Vi planlegger ferdig kode for motorstyring og logging, en kort byggeveiledning med bilder og en Python-mal for hver modell. Begge riggene må prøves før bruk i grupper.

### C1 · Når kommer mønsteret til den andre sensoren?

Prøv først papirmatingen fra Cordero-skanneren i B2. Lås sensorvogna i én posisjon og monter en lånt EV3-fargesensor lenger fram i papirets bevegelsesretning. La motoren trekke en papirstripe med et gråtonemønster i jevn fart forbi begge sensorene. Begge sensorene skal lese samme spor i samme høyde og logge reflektert lys med felles tidsakse. Se også [mønsteret og referansemerkene i versjon 1](g2024/ingmat2/_includes/robot/g2024/07-belt/01-lab.md).

**Alternativ for C1.** Hvis det er trangt rundt skanneren eller vi trenger en separat papirmater, bruk valsene, motoren og papirføringen fra [BANNER PRINT3R (31313), kalt PLOTT3R i modellbiblioteket](https://github.com/aacchhee/ev3-models/blob/45fb1bd780d7bfd1a4b10297f110a6495c602354/cad/bonus/geometry/models/plott3r/BUILD.md). Se særlig trinn 5–21, 93–97 og 118. Bruk papirstriper på høyst 55 mm og monter to faste fargesensorer over samme spor.

| Uke | Arbeid |
| --- | --- |
| 7 | Mål avstanden mellom sensorene. Prøv samme svarte og hvite felt under begge. Bruk to merker med kjent avstand og passeringstidene ved første sensor til å finne papirfarten etter at motoren har kommet i gang. |
| 8 | Bruk profilen fra første sensor og transportligningen $u_t + c u_x = 0$ til å forutsi når den grå toppen passerer den andre sensoren. Tegn den tidsforskjøvne profilen. Fyll inn ett steg med oppstrømsmetoden i Python-malen. |
| 9 | Hent fram målingene fra andre sensor. Sammenlign tidspunkt, bredde og høyde på toppen med begge beregningene. Gjenta med en annen fart. Hva endrer seg når dere bare endrer tidssteget i beregningen? |

Før utprøving må vi sjekke at papiret går rett med jevn fart, og at det blir flere målinger over det smaleste merket. Bruk samme måleserie til å undersøke stabilitet og numerisk utjevning. Da kan gruppa skille virkningen av regnemetoden fra variasjon mellom kjøringer.

### C2 · Fra én puls til stående bølger

**Vi har valgt veivmekanismen til Dragon Builders.** En veiv og en forbindelsesstang fører en skyvestang fram og tilbake. Fest en elastisk snor eller en myk fjær til skyvestanga slik at bevegelsen går på tvers av snora. Fest den andre enden til et fast punkt. Bruk små utslag, lite strekk og solide fester.

- **Byggegrunnlag.** Se [konkurransebidraget fra 2020](https://liga.robotika.sk/?id-assignment=74&id-team=213&page=solution), [rapporten med nærbilder på side 2–4 og utveksling på side 5](https://liga.robotika.sk/components/download_attachment.php?id=5a509a2a6aac3513c53664999c899a94), [videoen](https://youtu.be/8bC2o26liMA) og [EV3-programmet](https://liga.robotika.sk/components/download_attachment.php?id=bfc5d8530b122dc09d73ed170a2e4838). Laget oppgir tannhjul med 36 og 12 tenner for å tredoble turtallet. Vi må kontrollere hele drivverket mot [delelista for 45544](https://le-www-live-s.legocdn.com/sc/media/files/element-surveys/ev3/45544_element_survey-e40199b2a68b9ce583e2ad99844ce865.pdf) og lage egne byggetrinn. Laget oppgir ikke hvilket sett de brukte.
- **Første prøve.** Start med skyvestanga i en ytterstilling. Prøv én hel omdreining av veiva og stopp i samme stilling. Sjekk at opptaket viser én tydelig puls og en refleksjon med motsatt utslag. Kjør deretter veiva kontinuerlig og se etter minst én tydelig knute mellom endene.
- **Alternativ.** Prøv [løftearmen på Robot Educator, trinn 110–149](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/medium/BUILD.md) med små utslag fram og tilbake. Se også [LEGOs byggeveiledning](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt9f94cc95ebe17900/5f8801dd69efd81ab4debf02/ev3-medium-motor-driving-base.pdf?locale=en-us). Sjekk at armen kan snu raskt nok til å gi en stående bølge.

Film hele oppsettet med et fast kamera vinkelrett på bevegelsesplanet. Legg en målestokk og tydelige avstandsmerker i samme plan. Bruk godt lys og en rolig bakgrunn med tydelig kontrast.

| Uke | Arbeid |
| --- | --- |
| 7 | Send én puls. Finn bildene der pulstoppen passerer to merker på vei mot den faste enden. Bruk avstand og tidsforskjell til å anslå bølgefarten. |
| 8 | Forutsi når den reflekterte pulsen passerer et av merkene på vei tilbake, og hvilken vei utslaget peker. Sjekk opptaket. Sammenlign med en ferdig simulering av bølgeligningen $u_{tt}=c^2u_{xx}$ med fast ende. |
| 9 | Prøv noen få avtalte frekvenser. Finn drivfrekvensen fra motorens vinkellogg og den målte utvekslingen. Se etter punkter som nesten står stille. Mål avstanden mellom naboknuter, finn bølgelengden og sammenlign $fλ$ med bølgefarten fra uke 7. |

Hold lengde og strekk uendret mellom forsøkene. Før undervisning må vi finne en puls som kan følges gjennom flere bilder og en motorfart som gir synlige knuter. Sjekk hvor mange svingninger mekanismen gir per motoromdreining. Ta vare på et prøveopptak til bruk hvis en gruppe får et utydelig mønster.

#### Videoanalyse for C2

1. **Tell bilder i [Tracker Online](https://opensourcephysics.github.io/tracker-online/).** Start her. Åpne originalfilen, velg ett bilde per steg og les av bildenummer ved hvert merke. Sjekk [innstillingene for bildefrekvens](https://opensourcephysics.github.io/tracker-website/help/videos.html). Ved 120 opptak per sekund tilsvarer 12 bildeintervaller 0,10 s når alle originalbildene er bevart. En [saktefilm](https://www.vernier.com/til/3081) kan spilles av med en annen frekvens. Sjekk at hele målingen ligger i samme del av opptaket med konstant bildefrekvens.
2. **Merk punkter i nettleseren.** Bruk Tracker Online eller [jsTrack](https://justphysics.science/workspace/jstrack/) til å kalibrere avstand og markere pulstoppen i flere bilder. Eksporter posisjoner og tider til en tabell. Skill mellom å følge pulstoppen langs fjæra og å følge ett punkt på fjæra på tvers.
3. **Egen nettside på sikt.** Hvis opptakene er lette å gjenta, kan vi vurdere et verktøy som behandler video lokalt i nettleseren. Brukeren markerer endepunkter og oppgir lengde og opptaksfrekvens. Målet er å hente ut $u(x,t)$, vise et rom–tid-diagram, sammenligne med simuleringen og eksportere CSV. Første utprøving kan gjennomføres med bildetelling alene.

## Diskret matematikk

Gruppa velger **D1 sorteringskarusell** eller **D3 ferje** og beholder samme modell gjennom alle fem matematikkdagene i uke 10–14.

| Dag | Felles innføring | D1 · Karusell | D3 · Ferje |
| --- | --- | --- | --- |
| 1 | Mengder, mengdeoperasjoner, Venn-diagrammer, kartesiske produkt og potensmengder | Klassifiser brikker og plasser | Finn trygge tilstander |
| 2 | Utsagnslogikk, sannhetstabeller, disjunktiv normalform og gyldige argumenter | Rett en feil i sorteringsregelen | Rett en feil i reglene for avgang |
| 3 | Predikater, kvantorer, moteksempler og bevis | Finnes det alltid et lovlig hopp? | Finnes det alltid en lovlig overfart? |
| 4 | Delelighet, Euklids algoritme, kongruenser og lineære diofantiske ligninger | Hvilke plasser kan vi nå? | Kan to ferjer dele én kai? |
| 5 | Grafer, sammenheng, trær, bredde-først-søk (BFS) og dybde-først-søk (DFS) | Finn en rute med færrest hopp | Finn en løsning med færrest turer |

Vi planlegger ferdig kode for motorstyring og sensoravlesning. Gruppa bruker en Python-mal på datamaskinen til å undersøke regler og kontrollere beregninger. På dag 5 tegner gruppa grafen, utfører BFS og DFS for hånd og sammenligner søketrærne. Begrunn hvorfor BFS gir en korteste vei når alle trekk teller likt. Roboten utfører den valgte ruta og logger hva som skjer. Ingen av søkene skal programmeres på roboten.

### D1 · Hvilke plasser besøker karusellen?

Bygg en motordrevet skive med tolv plasser nummerert fra 0 til 11. Legg fargede brikker på skiva for hånd. En fast fargesensor leser brikken som stopper foran den. Bruk lyset på EV3 til å vise om brikken godkjennes. Ta brikkene av for hånd når skiva står stille.

| Dag | Arbeid |
| --- | --- |
| 1 | Finn nullstillingen. Kjør ett felt om gangen og sammenlign motorvinkel, plassnummer og avlest farge. Beskriv observasjonene som par av farge og plass. Tegn mengdene «tillatt farge» og «åpen plass» i et Venn-diagram. |
| 2 | En brikke skal godkjennes hvis og bare hvis fargen er tillatt og plassen er åpen. Finn et moteksempel til den utdelte regelen. Lag en sannhetstabell, skriv regelen på disjunktiv normalform og prøv rettelsen. Ta med en ukjent farge. |
| 3 | Tillat hopp på 2 eller 5 plasser framover. Sperr plass 10 som stoppested. Skiva kan passere den. Tegn pilene for lovlige hopp. Har hver åpen plass minst ett lovlig hopp? Finnes det én hopplengde som virker fra alle åpne plasser? Begrunn begge svarene. |
| 4 | Åpne alle plassene. Velg én fast hopplengde om gangen og prøv 2, 3 og 5 plasser. Forutsi når skiva kommer tilbake til start. Bruk kongruenser modulo 12 og største felles divisor til å forklare hvilke plasser skiva besøker. |
| 5 | Bruk hopp på 2 eller 5 fra plass 0 til plass 3. Finn en korteste vei først med alle plassene åpne og deretter med plass 10 sperret. Sammenlign med grafen fra dag 3. Prøv ruta og sammenlign med loggen. |

**Byggegrunnlag.** Bruk [dreiefoten fra H25](https://github.com/aacchhee/ev3-models/blob/45fb1bd780d7bfd1a4b10297f110a6495c602354/cad/education/geometry/models/robot-arm/BUILD.md) som i A2, uten løfteleddet. Tilpass stopperen i trinn 27–30 slik at akselen fortsatt har støtte og skiva kan dreie fritt. Merk nullstillingen og prøv en hel omdreining for hånd med motoren avslått. Med utveksling 3:1 gir 90° på motoren 30° på skiva, altså én plass.

Bruk [tolvdelingen og skissen fra versjon 1](g2024/ingmat2/_includes/robot/g2024/11-carousel/01-lab.md) og [fargebrikkene i Color Sorter, trinn 1–8](https://github.com/aacchhee/ev3-models/blob/main/cad/rovers/geometry/models/color-sorter/BUILD.md#samples-and-console). Vi trenger egne tegninger av endringen ved stopperen, den lette skiva og det faste sensorfestet. Sjekk at alle tolv felt og nullmerket fortsatt treffer etter flere runder.

**Alternativ for D1.** Hvis dreiefoten går tregt eller bommer på feltene, prøv dreieskiva fra [MindCub3r for hjemmesettet 31313](https://mindcuber.com/mindcub3r/mindcub3r.html). Kontroller utvekslingen på nytt. Education-varianten krever også utvidelsessettet 45560.

### D3 · Hvordan får bonden alle over elva?

Bruk kjørebasen fra Robot Educator (45544) som ferje. Den kjører fram og tilbake uten å snu. Legg en 60–80 cm bred elv av blått papir mellom to kaier. Bruk rette sideføringer og begge EV3-trykksensorene fra settet, én foran og én bak. Bonden er alltid om bord. Det er plass til høyst én passasjer i tillegg.

**Gruppa laster og losser for hånd.** Ved kai setter en student ulven, geita eller kålhodet i lasterommet, eller lar det stå tomt for en tur med bonden alene. En fargesensor leser en farge på passasjeren. Bruk en egen, gjenkjennelig farge i bunnen av det tomme rommet. Ved usikker avlesning blir ferja liggende til gruppa har kontrollert lasten.

1. Bekreft turen med midtknappen. Sjekk at passasjeren finnes på avgangssiden. Ulven og geita kan ikke være sammen uten bonden. Det samme gjelder geita og kålhodet.
2. La ferja vise hvorfor et ulovlig trekk blir avvist. Ved lovlig trekk kjører den automatisk fram eller tilbake. Bare trykksensoren på ankomstsiden skal utløse stopp ved kai.
3. Oppdater tilstanden først ved bekreftet ankomst. Hvis ferja bruker for lang tid, skal den stoppe og vente på kontroll. Ta ut eventuell last ved kai og vent på at sensoren registrerer tomt lasterom før neste valg.

| Dag | Arbeid |
| --- | --- |
| 1 | Test de tre brikkene, tomt lasterom og begge ankomststoppene ved lav fart. Beskriv de 16 mulige tilstandene med fire biter. Finn mengden av tilstander som bryter hver sikkerhetsregel. Hvilke tilstander er trygge? |
| 2 | Finn et moteksempel til den utdelte avgangsregelen. Lag en sannhetstabell for én delregel og skriv den på disjunktiv normalform. Rett regelen og vis ett godkjent og ett avvist trekk på ferja. |
| 3 | Tegn en pil for hver lovlige overfart mellom trygge tilstander. Har hver trygg tilstand minst ett lovlig trekk? Finnes det ett valg av last som virker i alle trygge tilstander? Ta med turer der bonden reiser alene. Begrunn begge svarene. |
| 4 | Mål tidene på en egen prøverute. Undersøk om to ferjer kan dele én kai i forsøket nedenfor. |
| 5 | Gå tilbake til grafen fra dag 3. Finn en løsning med færrest turer og begrunn hvorfor færre turer er umulig. Last og loss for hånd og sammenlign loggen med veien i grafen. Hva skjer hvis geita ikke får reise tilbake? |

#### Dag 4 · To ferjer, én kai

Bruk den samme ferja på en prøverute uten passasjerbrikkene. Den andre ferja følger en simulert rutetabell i Python på datamaskinen. Vi trenger bare én robot.

1. **Mål.** Velg én av kaiene som felles kai. Logg flere rundturer med trykksensorene. Mål overfartstid og liggetid ved begge kaier. Hvor lang tid går det mellom to ankomster til den samme kaia?
2. **Lag en rutetabell.** Velg en tidsskala og bruk målingene til å sette opp en fast rute i hele ruteminutter. Skill mellom variasjonen i målingene og den faste perioden i modellen. Legg til den simulerte ferja og se etter samtidige ankomster.
3. **Regn og begrunn.** Prøv også felleseksemplet med ankomster ved $4+12n$ og $10+18m$ ruteminutter, der $n,m$ er ikke-negative heltall. Når møtes ferjene første gang, og hvor ofte gjentar møtet seg? Sett opp en diofantisk ligning og bruk Euklids algoritme til å avgjøre om ferjene kan møtes hvis den andre ferjas første ankomst flyttes fra minutt 10 til minutt 11.
4. **Prøv en ny betingelse.** Hver ferje trenger kaia i to ruteminutter. Neste ferje kan legge til når den første går. Er det nok å unngå samtidige ankomster? Velg en første ankomst for den andre ferja som hindrer overlapp, og begrunn hvorfor rutetabellen holder for alle turer.

#### Byggeveiledninger for ferja

[Robot Educator i modellbiblioteket](https://github.com/aacchhee/ev3-models/tree/main/robots/driving-base) har illustrerte trinn og en redigerbar modell.

- [Kjørebasen med to store motorer](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/BUILD.md) gir ferja hjul og framdrift.
- [Trykksensor foran](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/touch/BUILD.md) brukes ved kjøring framover. Monter den andre trykksensoren bak for rygging.
- [Feste for framovervendt fargesensor](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/color-front/BUILD.md) viser hvordan sensoren kan festes. Tilpass plasseringen så den leser brikken i lasterommet.

Bakre sensorfeste, lasterom og kaier trenger egne byggetrinn. Før bruk i grupper må vi kontrollere delelista, sikre at begge kaiene treffer riktig trykksensor og prøve gjentatte turer med og uten last.

## Parkerte ideer

### Varmestav · Kan vi forutsi temperaturen ved den tredje sensoren?

Vi har lagt bort det opprinnelige B1-forslaget for våren 2027. Det krever en aluminiumsstav, et vannbad og tre ekstra temperaturfølere på en felles målestasjon.

Bygg et stativ som holder en 24 cm lang aluminiumsstav med tre NXT-temperatursensorer i god kontakt med staven. Mål 6, 12 og 18 cm fra den varme enden. Fest sensorene likt. Sett den ene enden i et stabilt vannbad med varmt vann, høyst 60 °C. Hold klossen og kontaktene unna vannet. Se [forsøk B og skissen i versjon 2](g2024-v2/ingmat2/modules/robot/g2024v2/robot-04-fields.qmd).

| Uke | Arbeid |
| --- | --- |
| 4 | Sammenlign sensorene ved romtemperatur. Logg alle tre i omtrent 20 minutter under oppvarming. Mål også vanntemperaturen ved start og slutt. Legg til side kurven fra 18 cm. |
| 5 | Bruk oppgitte materialdata, starttemperatur og randbetingelser. Fyll inn ett tidssteg for varmeligningen i Python-malen. Sammenlign med målingene ved 6 og 12 cm. Hva skjer med resultatet når tidssteget endres? |
| 6 | Lag en prognose for temperaturen ved 18 cm etter fem minutter. Hent fram den tredje kurven, beregn avviket og undersøk hvordan det endrer seg over tid. |

Isolasjon er et valgfritt gjentaksforsøk med samme stav. La staven kjøle seg ned før neste forsøk. De tre sensorene gir én felles målestasjon. Grupper kan bestille hver sin økt eller dele en måleserie. Før første økt må vi prøve samtidig logging fra alle tre sensorene og lagre en komplett måleserie i reserve.

### Dimensjonskontroll · Kan vi stole på volumet?

Vi tar vare på dette treukersprosjektet for et senere kull. Før vi tilbyr det, må vi prøve om målehodet gir stabile avlesninger og om gruppene rekker å kalibrere det i første økt.

Bygg en målestasjon med en fast plate og et bevegelig målehode. Bruk motorens vinkelmåler til å måle forskyvningen og en trykksensor til å registrere kontakt. [Skyvelæret i versjon 1](g2024/ingmat2/_includes/robot/g2024/04-gauge/01-lab.md) viser måleprinsippet. Den motoriserte varianten trenger en egen byggeveiledning og en prøve av hvordan målehodet stopper.

| Uke | Arbeid |
| --- | --- |
| 1 | Kalibrer med gjenstander av kjent lengde. Mål diameter og høyde på flere sylinderformede bokser gjentatte ganger. Anslå feilgrenser fra kalibreringen og gjentakelsene. |
| 2 | Bruk $V(d,h)=\pi d^2h/4$ og de partiellderiverte til å undersøke hva én millimeter feil i diameter eller høyde betyr for volumet. Sammenlign førsteordens Taylor-tilnærming med en direkte beregning. |
| 3 | Vurder en ny sylinder med et oppgitt minstekrav til volum. Bruk feilgrensene til å velge mellom å godkjenne, avvise eller måle på nytt. Kontroller avgjørelsen med uavhengige mål. |

Som fordypning kan gruppa finne en grense for restleddet i Taylor-tilnærmingen og sammenligne med det eksakte volumintervallet for de oppgitte målegrensene.
