# Bølgepuls og stående bølger

[Bølgemaskin i Brick Studio](https://aacchhee.github.io/brickstudio/?view=guides&robot=wave-driver&lang=nb)

**Hvordan måler dere farten til en bølge som ser ut til å stå stille?**

En snor er festet i den ene enden, og en mekanisme med veiv beveger den andre. Ett enkelt rykk sender en **puls** bortover snora. Går veiva jevnt rundt, kan snora svinge fram og tilbake uten at bølgen ser ut til å flytte seg. Det er en **stående bølge**. Dere skal finne bølgefarten på begge måter og se om svarene stemmer.

[Velg prosjekt](valg.md) · [Skisse og bildetelling](utstyr/bolge.md) · <a href="notatboker/bolger.ipynb" download>Jupyter-notatbok</a> · [Kjør og mål](data.md)

![Mekanisme med veiv, forbindelsesstang og to parallelle glidestenger](bilder/bolge.webp)
*Veiva gjør en rotasjon om til en bevegelse på tvers av snora. I opptaket kan dere telle veivrunder og følge utslaget.*

## Før dere begynner

**Målingen.** Dere måler i en film. Eksempeldataene har 120 bilder i sekundet. Fra bilde 12 til bilde 18 går det seks bildeintervaller, altså 6/120 = 0,05 s. Stedet langs snora leser dere av i piksler og regner om til meter. Flytter pulsen seg 0,15 m på den tiden, er farten 3 m/s.

**Matematikken.** Snoras utslag $u(x,t)$ har fortegn. Det er positivt over hvilelinja i bildet og negativt under den. Både pulsen og den stående bølgen følger **bølgeligningen**

$$
u_{tt}=c^2u_{xx},
$$

der $c$ er bølgefarten. Den avhenger av snora og hvor stramt den er spent, ikke av hvordan vi setter den i bevegelse. Derfor venter vi samme $c$ begge gangene.

I en stående bølge er det noen punkter som nesten ikke beveger seg. De heter **knuter**, og det er en halv bølgelengde mellom to naboknuter. Er avstanden 0,3 m, er bølgelengden $\lambda$ = 0,6 m. Svinger snora $f=5$ ganger i sekundet, er farten $c=f\lambda=3$ m/s.

| Uke | Spørsmål | Matematikk |
| ---- | ----------- | ------------ |
| 7 | Hvor fort går pulsen fra A til B? | Utslag som funksjon av sted og tid |
| 8 | Når og hvordan kommer pulsen tilbake? | Bølgeligningen og faste ender |
| 9 | Kan knutene gi dere samme fart? | Stående bølger |

## Kom i gang

Hver uke har et eget kodevindu her på siden. Klikk i koden og trykk **Shift + Enter**. Dere kan gå rett til uka dere jobber med. Ta med egne valg fra forrige uke ved å skrive dem inn i det nye vinduet.

Bygg bølgemaskinen med håndhjul. La motoren stå uten kabel. Film forsøket, tell veivrunder og la `motorfil` stå tom. På denne riggen er avstanden mellom festene 2,4 m. Har dere ingen egnet film, bruker dere de simulerte observasjonene i alle tre ukene. De gjelder en annen snor på 1,1 m.

<details>
<summary>Egen video · fra bildenummer og piksler til observasjoner i Python</summary>

Bruk [skissen og veiledningen for bildetelling](utstyr/bolge.md). Sett `kilde = "egen"`. Finn den opprinnelige bildefrekvensen i opptaket. Sakte avspilling kan ha en annen frekvens.

**Pulsen ut og tilbake**

Skriv inn `bilder_s` i bilder per sekund, `skala` i piksler per meter og snorlengden `lengde_m` i meter. Legg null ved venstre ende og bruk positivt utslag opp fra hvilelinja.

Skriv én rad i `utreise` per bilde dere har valgt. Hver rad er et tallsett med bildenummer, sted i piksler fra null og utslag i piksler. Begynn ved A og avslutt ved B. Vent med den separate lista `retur` til dere har laget anslaget i uke 8. Bruk samme video og tidsnull begge veier. Før radene i tidsrekkefølge. Ved passeringen på vei tilbake bruker dere samme pikselposisjon for merke B som på vei ut.

**Den stående bølgen**

Finn et annet opptak med samme snorlengde og strekk. Mål skalaen på nytt og skriv den i `knuteskala`. Legg posisjonene til naboknutene i `knuter_px` fra venstre mot høyre.

Fyll inn `telling` med første bildenummer, siste bildenummer, bilder per sekund og antall veivrunder i intervallet. Bruk hele bildenummer. Hvis mønsteret er utydelig eller en del av opptaket mangler, bevar observasjonene. Velger dere `kilde = "sim"`, må dere også hente pulsfarten fra den simulerte serien før dere sammenligner. Merk kilden.

</details>

<details>
<summary>Hvis videoen har en tilhørende motorlogg</summary>

Finn **begge endepunktene** for tellingen ved hjelp av fysiske referanser dere kan kjenne igjen i videoen og loggen. Et tidsmerke fra et program kan ikke alene vise hvilket bilde som hører til.

Oppgi `motorfil` og mål antall veivrunder per motorrunde i `veiv_per_runde`. Standardfeltet for motorgrader er `port = "A_deg"`. Endre navnet hvis loggen bruker en annen port.

Velg to målte tidspunkter i loggen og skriv dem i sekunder i `motortider`. Sjekk at de avgrenser samme tidsrom som i videoen før dere setter `bekreftet = True`. Ved tvil lar dere `motorfil` stå tom og bruker frekvensen fra videoen.

</details>

## Uke 7 · Hvor fort går pulsen fra A til B?

**Finn bølgefarten og undersøk hvor mye ett bilde fra eller til betyr.** Dere skal bruke denne farten til å forutsi returen. Da må dere følge samme del av pulsen hele veien.

### Hva er det som flytter seg?

Bruk «Utslag og hastighet» i PDE. Tegn først hvordan posisjonen til pulstoppen endrer seg med tiden. Tegn deretter hvordan utslaget ved ett fast merke endrer seg når pulsen passerer. Hvilken av de to skissene viser det samme som grafen i programmet?

Med `kilde = "raa"` får dere simulerte bildetellinger for pulsen på vei ut.

::: {#python-7 .ukekode prosjekt="bolger"}
[Last ned bolger.py](kode/bolger.py){download="bolger.py"}
:::

I utskriften passerer pulsen merke A på første rad og merke B på siste rad. Radene imellom viser hvor den samme toppen var underveis. Finn igjen disse punktene i grafen.

### Fra bilder til meter og sekunder

Bruk bildetellingen eller [tabellen over utreisen](kode/sim_bolger.csv). Før opp bildefrekvens, målestokk og snorlengde $L$. Sjekk én rad for hånd.

| Fra opptaket | Slik leser dere verdien |
| --- | --- |
| `bilde` og `fps` | Når første bilde er 0, er tiden i sekunder bildenummer delt på bilder per sekund. |
| `x_px` og `px_per_m` | Del pikselposisjonen på antall piksler per meter for å få stedet langs snora i meter. |
| `utslag_px` | Fortegnet viser hvilken side av hvilelinja pulsen er på. |

Fra bilde 8 til 18 ved 100 bilder/s går det 0,10 s. Flytter toppen seg 0,30 m på den tiden, er farten 3,0 m/s. Bruk nå merkene A og B i deres eget opptak.

$$
c=\frac{x_B-x_A}{t_B-t_A}.
$$

Sjekk om punktene mellom A og B passer med denne farten. Hva blir resultatet hvis dere flytter avlesningen ved B ett bilde fram?

**Lagre posisjonsgrafen** og farten i m/s. Merk av $x_B$ og $t_B$. Der begynner neste del av reisen.

## Uke 8 · Når og hvordan kommer pulsen tilbake?

**Forutsi både bildet der pulsen passerer B på vei tilbake, og hvilken side av hvilelinja den ligger på da.** Det ene spørsmålet handler om reiseveien. Det andre handler om hva som skjer ved en fast ende.

### Før dere ser returen

Finn avstanden fra B til den faste enden ved $L$. Tegn veien fra B til enden og tilbake til B. Med farten fra uke 7 får dere forventet tid

$$
t_{\text{retur}}=t_B+\frac{2(L-x_B)}{c}.
$$

Gang med `fps` og rund av til nærmeste bildenummer. Skisser det forventede utslaget med fortegn. Hva krever randvilkåret $u(L,t)=0$ når pulsen treffer enden? Lagre både bildetallet og skissen.

### Finn B på vei tilbake

Sett nå `kontroll = True` og les returen fra egen film eller [den simulerte tabellen](kode/sim_bolger_kontroll.csv). Finn raden med samme **sted** som B på vei ut. Sjekk at dere følger samme del av pulsen etter refleksjonen.

::: {#python-8 .ukekode prosjekt="bolger" program="returpuls"}
[Last ned returpuls.py](kode/returpuls.py){download="returpuls.py"}
:::

Stemmer fortegnet? Finn forskjellen mellom observert og forventet bildenummer, og regn den om til sekunder. Sammenlign med virkningen av ett bilde i uke 7.

### Hva viser en modell med faste ender?

Sett `vis_modell = True`. Programmet løser bølgeligningen $u_{tt}=c^2u_{xx}$ med to faste ender og $c\Delta t/\Delta x=1$. To startprofiler som er forskjøvet én rute fra hverandre, sender en trekantpuls mot høyre.

Den nye grafen viser relativt utslag ved B. Startpulsen har samme fortegn som dere målte ved B på vei ut. Finn midten av den første pulsen som kommer tilbake, og les av tidspunkt og fortegn. Hvilken av skissene fra uke 7 passer til denne grafen?

**Legg anslaget, opptaket og modellen ved siden av hverandre.** Hvor godt stemmer de? Hva kan være forskjellig ved en ideell fast ende og en ende med en mekanisme?

## Uke 9 · Kan knutene gi dere samme fart?

**Finn et nytt mål for bølgefarten uten å bruke reisetiden fra A til B.** Denne gangen trenger dere frekvensen $f$ i Hz og bølgelengden $\lambda$ i meter.

Se på «Stående bølger og drevet ende» i PDE. Har dere opptak ved flere frekvenser, se etter steder som nesten står stille gjennom flere hele svingninger. Det er ikke sikkert alle svingemønstrene er synlige. Velg et tydelig mønster med samme lengde og strekk som i pulsopptaket.

### Hvor mange svingninger per sekund?

Én veivrunde gir én svingning. Fra første til ellevte gang prikken på øyet snur helt til høyre går det ti runder. Del antall runder på antall sekunder. I [den simulerte bildetellingen](kode/sim_bolger_telling.csv) står det hvor mange runder som har gått siden tellingen begynte.

**Med håndhjul** bruker dere frekvensen fra videoen og går rett til kodevinduet. **Med simulering eller eldre motorisert opptak** kan dere sjekke resultatet mot [motorvinklene](kode/sim_bolger_motor.csv) eller en logg fra samme tidsrom som bildetellingen.

1. Trekk første motorvinkel fra siste og del absoluttverdien på 360°.
2. Gang antall motorrunder med målt antall veivrunder per motorrunde.
3. Del på varigheten i sekunder og sammenlign med frekvensen fra bildetellingen.

::: {#python-9 .ukekode prosjekt="bolger" program="staende_bolger"}
[Last ned staende_bolger.py](kode/staende_bolger.py){download="staende_bolger.py"}
:::

### Hvor lang er en bølge?

Tegn knutene fra filmen eller [den simulerte tabellen](kode/sim_bolger_knuter.csv) på en tallinje i meter. Mål avstanden mellom hvert par av **naboknuter**. Hvis avstandene spriker litt, hvilken verdi vil dere bruke for $d$? Begrunn valget.

Bruk $\lambda=2d$ og regn ut bølgefarten $f\lambda$. Finn avviket fra $c$ i uke 7 i m/s. Hvilken av de to metodene stoler dere mest på, og hvorfor?

**Vil dere prøve hvor følsom metoden er?** Flytt én antatt knute noen piksler. Sammenlign utslaget på farten med det dere fikk da dere endret ett bildenummer.

## Vis fram de to fartsanslagene

Oppgi kilde og målestokk. Vis pulsgrafen og sammenlign forventet og observert refleksjon. Bruk knuteskissen og de to fartsanslagene til å forklare hvor godt metodene stemmer overens.

**Til hver enkelt** · Hvorfor er avstanden mellom naboknuter bare en halv bølgelengde?

## Egne målinger {#opptak}

{{< include nett/_hjelp/bolger.md >}}

<details>
<summary>Om modellen og bildekilder</summary>

Bygger på [Dragon Builders](https://liga.robotika.sk/?id-assignment=74&id-team=213&page=solution). Tilpasset og tegnet av Andrey Chesnokov, Brick Studio · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [LDraw-deler og lisenser](https://github.com/aacchhee/ev3-models/blob/main/ldraw/AUTHORS.md).

</details>
