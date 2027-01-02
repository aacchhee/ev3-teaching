# Bølgepuls og stående bølger

**Hvordan måler dere farten til en bølge som ser ut til å stå stille?**

En snor er festet i den ene enden, og en mekanisme med veiv beveger den andre. Ett enkelt rykk sender en **puls** bortover snora. Går veiva jevnt rundt, kan snora svinge fram og tilbake uten at bølgen ser ut til å flytte seg. Det er en **stående bølge**. Dere skal finne bølgefarten på begge måter og se om svarene stemmer.

::: {.nett}
[Velg prosjekt](valg.md) · [Bølgemaskinen og filmen](utstyr/bolge.md)
:::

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

::: {.nett}
Alt skjer her på siden. Klikk i et kodevindu og trykk **Shift + Enter**. Eksempelmålinger ligger klare, så dere kan gå rett til uka dere jobber med.

Vil dere heller jobbe på egen maskin? [Last ned hele prosjektet](pakker/bolger.zip). Der ligger de samme oppgavene som Jupyter-notatbok og som vanlige Python-filer.
:::
::: {.maskin}
Klikk i en kodecelle og trykk **Shift + Enter**. Eksempelmålinger følger med, så dere kan gå rett til uka dere jobber med.
:::

### Egne målinger {#opptak}

Vent med dette til dere har en film. Her er det kameraet som måler.

1. **Bygg** [bølgemaskinen med håndhjul](https://aacchhee.github.io/brickstudio/?view=guides&robot=wave-driver&lang=nb) og gjør [sjekkene før første puls](utstyr/bolge.md). La motoren stå uten ledning. Snora er 2,4 m mellom festene.
2. **Film to forsøk** rett ovenfra med samme strekk i snora, først én puls med retur, så en stående bølge i minst ti hele veivrunder.
3. **Les av filmen** bilde for bilde. [Slik finner dere bildenummer og piksler](utstyr/bolge.md#fra-piksler-til-meter).
4. **Skriv inn tallene.** Hver rad i `utreise` er ett bilde, for eksempel `(24, 36, 10)` for bilde 24, 36 piksler fra venstre ende og 10 piksler utslag. Begynn ved merke A og avslutt ved merke B. Vent med `retur` til uke 8 og med knutene og veivrundene til uke 9. Bytt `egne=False` til `egne=True` og kjør cellen. Nå bruker alle ukene målingene deres.

::: {#egne .ukekode prosjekt="bolger" program="maalinger"}
:::

<details>
<summary>Hvis tallene ikke vil være med</summary>

- Bruk bildefrekvensen kameraet tok opp med. Sakte avspilling kan vise en annen.
- Legg null ved venstre ende. Utslag opp fra hvilelinja er positive.
- På vei tilbake bruker dere samme pikselposisjon for merke B som på vei ut.
- Blir dere stående med eksemplet i uke 9, bruker dere også pulsfarten fra eksemplet i uke 7. Snora der er bare 1,1 m.

Med `egne=False` er dere tilbake til eksempelmålingene. Skriv på figurene hvilke målinger som er simulerte.

</details>

## Uke 7 · Hvor fort går pulsen fra A til B?

**Finn bølgefarten og undersøk hvor mye ett bilde fra eller til betyr.** Dere skal bruke denne farten til å forutsi returen. Da må dere følge samme del av pulsen hele veien.

### Hva er det som flytter seg?

Bruk «Utslag og hastighet» i PDE. Tegn først hvordan posisjonen til pulstoppen endrer seg med tiden. Tegn deretter hvordan utslaget ved ett fast merke endrer seg når pulsen passerer. Hvilken av de to skissene viser det samme som grafen i programmet?

Eksemplet har bildetellinger fra en simulert puls på ei snor på 1,1 m.

::: {#python-7 .ukekode prosjekt="bolger" program="uke7"}
:::

I utskriften passerer pulsen merke A på første rad og merke B på siste rad. Radene imellom viser hvor den samme toppen var underveis. Finn igjen disse punktene i grafen.

### Fra bilder til meter og sekunder

Finn bildefrekvensen, målestokken og snorlengden $L$ i utskriften. Sjekk én rad for hånd.

| I utskriften | Slik leser dere verdien |
| --- | --- |
| Bilde og bilder/s | Når første bilde er 0, er tiden i sekunder bildenummer delt på bilder per sekund. |
| Sted og piksler/m | Del pikselposisjonen på antall piksler per meter for å få stedet langs snora i meter. |
| Utslag | Fortegnet viser hvilken side av hvilelinja pulsen er på. |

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

Gang med antall bilder per sekund og rund av til nærmeste bildenummer. Skisser det forventede utslaget med fortegn. Hva krever randvilkåret $u(L,t)=0$ når pulsen treffer enden? Lagre både bildetallet og skissen.

### Finn B på vei tilbake

Sett nå `kontroll = True` og les returen. Finn raden med samme **sted** som B på vei ut. Sjekk at dere følger samme del av pulsen etter refleksjonen.

::: {#python-8 .ukekode prosjekt="bolger" program="uke8"}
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

Én veivrunde gir én svingning. Fra første til ellevte gang prikken på øyet snur helt til høyre går det ti runder. Del antall runder på antall sekunder. Utskriften viser første og siste bilde og hvor mange veivrunder som gikk imellom.

I eksemplet er det en motor som dreier veiva. Da kan dere sjekke frekvensen på en måte til.

1. Trekk motorvinkelen ved start fra vinkelen ved slutt og del absoluttverdien på 360°.
2. Gang antall motorrunder med antall veivrunder per motorrunde.
3. Del på varigheten i sekunder og sammenlign med frekvensen fra bildetellingen.

::: {#python-9 .ukekode prosjekt="bolger" program="uke9"}
:::

### Hvor lang er en bølge?

Med egne målinger setter dere null ved det bevegelige øyet. Skriv inn knutene i piksler fra dette punktet i `knuter_px`, med det faste festet til slutt. Sjekk at siste verdi delt på `knuteskala` gir snorlengden. I `telling` skriver dere første og siste bildenummer, bilder per sekund og antall hele runder. Fra første til ellevte vending mot høyre er det ti runder.

Tegn knutene fra utskriften på en tallinje i meter. Mål avstanden mellom hvert par av **naboknuter**. Hvis avstandene spriker litt, hvilken verdi vil dere bruke for $d$? Begrunn valget.

Bruk $\lambda=2d$ og regn ut bølgefarten $f\lambda$. Finn avviket fra $c$ i uke 7 i m/s. Hvilken av de to metodene stoler dere mest på, og hvorfor?

**Vil dere prøve hvor følsom metoden er?** Flytt én antatt knute noen piksler. Sammenlign utslaget på farten med det dere fikk da dere endret ett bildenummer.

## Vis fram de to fartsanslagene

Si om målingene er egne eller simulerte, og oppgi målestokken. Vis pulsgrafen og sammenlign forventet og observert refleksjon. Bruk knuteskissen og de to fartsanslagene til å forklare hvor godt metodene stemmer overens.

**Til hver enkelt** · Hvorfor er avstanden mellom naboknuter bare en halv bølgelengde?

<details>
<summary>Om modellen og bildekilder</summary>

Bygger på [Dragon Builders](https://liga.robotika.sk/?id-assignment=74&id-team=213&page=solution). Tilpasset og tegnet av Andrey Chesnokov, Brick Studio · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [LDraw-deler og lisenser](https://github.com/aacchhee/ev3-models/blob/main/ldraw/AUTHORS.md).

</details>
