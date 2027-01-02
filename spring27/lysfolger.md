# Lysfølger

[Lysfølger i Brick Studio](https://aacchhee.github.io/brickstudio/?view=guides&robot=light-follower&lang=nb)

**Hvor bør sensoren peke for å få mer lys?**

Et solcellepanel gir mest strøm når det peker mot sola. Her er sola en bordlampe, og panelet er en lyssensor som to motorer kan dreie. Etter tre uker skal dere kunne velge én liten bevegelse og si på forhånd hvor mye mer lys den gir.

[Velg prosjekt](valg.md) · [Dreiefot og skisse](utstyr/dreiefot.md) · <a href="notatboker/lysfolger.ipynb" download>Jupyter-notatbok</a> · [Kjør og mål](data.md)

![Lysfølger med dreiefot, vippbart hode og fri kabelbue](bilder/lys.png)
*Foten svinger sensoren fra side til side. Leddet i hodet vipper den opp og ned.*

## Før dere begynner

**Målingen.** Én motor svinger sensoren til siden, og en annen vipper den opp og ned. Begge vinklene måles i grader. Sensoren gir et tall i prosent, og et høyere tall betyr mer lys. Tallet varierer litt selv når sensoren peker samme vei. I eksempeldataene ga svingvinkelen 10° verdiene 68, 66 og 67 %. Ville dere beholdt en ny retning hvis lyset økte fra 40 til 42 %?

**Matematikken.** Lyset er en funksjon av to variabler, $I(\alpha,\beta)$, der $\alpha$ er sving og $\beta$ er vipp. Dette er et utsnitt av målingene, avrundet til hele prosent.

| | $\alpha=-30°$ | $\alpha=-20°$ | $\alpha=-10°$ |
| --- | ---: | ---: | ---: |
| $\beta=-10°$ | 22 | 28 | 34 |
| $\beta=0°$ | 27 | 35 | 46 |
| $\beta=10°$ | 28 | 39 | 52 |

Følg den midterste raden. Lyset øker med 19 prosentpoeng på 20°. Det er omtrent 1 prosentpoeng per grad sving. Den midterste kolonnen viser på samme måte hva vipping gir. De to stigningene utgjør til sammen **gradienten**. Den peker i retningen der lyset øker raskest.

| Uke | Spørsmål | Matematikk |
| ---- | ----------- | ------------ |
| 1 | Hvor mye varierer to like målinger? | Snitt gjennom en flate |
| 2 | Hvor på lysflaten kan en liten dreining hjelpe? | Flate og nivåkurver |
| 3 | Hvilken bevegelse gir mer lys, og hvor mye? | Gradient og lineær tilnærming |

## Kom i gang

Hver uke har et eget kodevindu her på siden. Klikk i koden og trykk **Shift + Enter**. Dere kan gå rett til uka dere jobber med. Ta med egne valg fra forrige uke ved å skrive dem inn i det nye vinduet.

<details>
<summary>Egne målinger med lysfølgeren · opptak, vinkler og nullstilling</summary>

Før det automatiske sveipet sjekker dere at kabelen kan følge hodet hele veien mellom [stopperne](utstyr/dreiefot.md). Ikke flytt hodet for hånd mellom målepunktene.

**Hvilke filer trenger dere?**

Med `A2.py` følger dere [startrekkefølgen for lysfølgeren](utstyr/dreiefot.md). Velg bryter 1, omgivelseslys på 3, motorgrader på C og B og variablene `ready` og `ferdig`. Bruk 50 ms og 330 s uten hendelser. Sjekk minst tre stabile avlesninger per stopp. Sett `kilde = "egen"` i kodevinduet og legg filnavnene inn i `filer` etter hvert.

| Uke | Opptak | Navn i `filer` |
| --- | --- | --- |
| 1 | `forsok = 1` og deretter `forsok = 2` i hver sin fil | `sveip1` og `sveip2` |
| 2 | `forsok = 3` med alle 63 vinkelparene i én fil | `nett` |
| 3 | `forsok = 4` med én bevegelse og nettet fra uke 2 | `steg` og `nett` |

I uke 3 setter dere `a0` og `b0` til det indre nettpunktet dere valgte med `i, j`. Sett `a1` og `b1` til målet i `A2.py`. Minst én vinkel må endres mer enn 2°. Bruk de samme vinkelparene i `maal` når dere [leser filene](#opptak).

**Fra motorgrader til retning**

Sjekk første kontakt med vannrett hode i hver fil. Les `C_deg` og `B_deg` fra raden ved 0 ms. De første tellerverdiene $C_0,B_0$ gir nullparet $(C_0-195,B_0)$. Hvis C viser 30 og B viser 80, blir paret `(-165, 80)`. Kontroller mot gradskiva.

Gi programmet et eget nullpar per fil. Bytt ut eksempeltallene og legg til `"steg"` når dere kommer til kontrollen.

~~~python
null = {
    "sveip1": (-165, 80),
    "sveip2": (-155, 75),
    "nett": (-170, 78),
}
~~~

Med denne ordboka velger programmet −3 og +5 motorgrader per grad, sving fra −60° til 60° i steg på 15° og sju vippevinkler fra −40° til 40°. Sjekk at bryteren forblir ute etter at den slipper. Behold returen og minst to sluttrader med `v_ferdig = 1`. Simuleringen har andre vinkler og motsatte fortegn.

Hvis automatisk sveip mangler eller lyskurven er ubrukelig, bevar originalene og fortsett på samme sted med `kilde = "sim"`. Merk hvilke målinger som er simulerte.

</details>

## Uke 1 · Hvor mye varierer to like målinger?

**Bestem hvor stor en lysøkning må være før dere vil kalle den tydelig.** Dere skal bruke den samme grensen når dere tester bevegelsen i uke 3.

### Finn samme retning på vei ut og tilbake

I simuleringen står lampa fast. Sensoren sveiper først den ene veien, så tilbake. Begge sveipene vises i stigende vinkelorden i utskriften. Hvordan ser dere i [måletabellen](kode/sim_lysfolger.csv) at sensoren har snudd?

Skisser først hvordan dere tror lyset varierer når sensoren sveiper forbi lampa med hodet vannrett. Dette er et snitt gjennom lysflaten, slik dere så i «Visualisering» i Felles.

::: {#python-1 .ukekode prosjekt="lysfolger"}
[Last ned lysfolger.py](kode/lysfolger.py){download="lysfolger.py"}
:::

Sammenlign de to kurvene med skissen. Ved hvilken vinkel får sensoren mest lys på vei ut og på vei tilbake?

Med en lysfølger kan dere begynne med lampeprøven i utstyrsguiden. Flytter toppen seg når lampa flyttes? Lås så lampa i én stilling og bruk to automatiske sveip i motsatte retninger med vannrett hode.

### Hva teller som en forbedring?

1. Finn `sveip1` og `sveip2` i tabellen. Velg tre vinkler, gjerne én nær toppen og én på hver side.
2. Les av lyset i begge sveipene ved **samme vinkel**. Regn ut absoluttverdien av forskjellen for hånd. Forskjellen mellom 40 og 42 % er to prosentpoeng.
3. Sammenlign med resten av kurvene. Hvilken grense i prosentpoeng ville dere satt hvis dere bare fikk prøve den nye retningen én gang?

**Lagre kurvene og begrunnelsen for grensen.** Noter hva som skjedde da dere flyttet lampa, eller hvilken prøve dere fortsatt mangler dersom dere bruker simuleringen.

## Uke 2 · Hvor på lysflaten kan en liten dreining hjelpe?

**Finn ut hvordan lyset endrer seg på hver side av ett punkt.** Sveipene viste hva som skjedde når sensoren svingte. Nå kan den også vippe. Vi kaller svingvinkelen $\alpha$, vippevinkelen $\beta$ og lysmålingen $I(\alpha,\beta)$.

### Les kartet over retninger

Finn `nett` i [måletabellen](kode/sim_lysfolger.csv). I simuleringen kombinerer vi ni svingvinkler med sju vippevinkler. Velg én vippevinkel og følg den tilhørende raden over flaten. Hvor i nivåkurvekartet ligger det samme snittet?

::: {#python-2 .ukekode prosjekt="lysfolger" program="lysflate"}
[Last ned lysflate.py](kode/lysflate.py){download="lysflate.py"}
:::

Ved egne målinger stopper lysfølgeren automatisk ved hvert vinkelpar i planen. Sammenlign det største vinkelavviket i utskriften med avstanden mellom stoppene. Programmet tillater høyst 1° feil.

Er avviket lite i forhold til steget, bruker dere de planlagte vinklene i nettet slik at radene passer sammen. Behold målte vinkler i råfila. Gjenta sveipet hvis avviket er for stort.

### Undersøk den svarte prikken

Prøv `i, j = 3, 3`. Python teller fra 0. Første tall velger svingkolonne, andre tall velger vipperad. Stemmer vinklene i utskriften med plasseringen av prikken?

Velg et indre punkt med synlig stigning. Finn de to naboene langs svingaksen og de to langs vippeaksen i utskriften. Hvor store er forskjellene mellom naboene sammenlignet med variasjonen fra uke 1?

**Lagre flaten og nivåkurvene.** Merk av punktet dere vil bruke videre. De simulerte kontrollene starter alle i sentrum (0°, 0°), så sett da `i, j = 4, 3` igjen.

## Uke 3 · Velg én bevegelse og prøv den

**Bruk gradienten til å velge en retning og anslå hvor mye lys dere vinner.** Et godt valg bør gi en økning som dere også klarer å skille fra variasjonen mellom sveipene.

### Hvilken vei øker lyset?

Bruk «Gradient og stivalg» i Felles og [eksemplet med fire naboer](tangent.md). Anslå $I_\alpha$ og $I_\beta$ i prosentpoeng per grad. For hvert nabopar deler dere lysforskjellen på vinkelen mellom naboene.

Et steg $(h,k)$ endrer svingvinkelen med $h$ grader og vippevinkelen med $k$ grader. For små steg er forventet endring i lys

$$
\Delta I\approx I_\alpha h+I_\beta k.
$$

Ved egne målinger velger dere et lite steg som holder begge vinklene innenfor området dere har målt. I simuleringen velger dere **én** av disse prøvene fra (0°, 0°).

| Prøve | Sving $h$ | Vipp $k$ |
| --- | ---: | ---: |
| `steg1` | 5° | 0° |
| `steg2` | 0° | 5° |
| `steg3` | 5° | 5° |
| `steg4` | −5° | 0° |
| `steg5` | 0° | −5° |

Tegn steget som en pil på nivåkurvekartet. Skriv ned anslaget i prosentpoeng og bytt ut `"steg1"` i `prove = "steg1"` med navnet dere valgte.

::: {#python-3 .ukekode prosjekt="lysfolger" program="lyssteg"}
[Last ned lyssteg.py](kode/lyssteg.py){download="lyssteg.py"}
:::

### Var det verdt å flytte sensoren?

Sett nå `kontroll = True`. Bruk begge de nye målingene i [kontrollserien](kode/sim_lysfolger_kontroll.csv). Trekk lyset før bevegelsen fra lyset etterpå.

Hvor langt var den målte endringen fra anslaget? Var økningen stor nok til å passere grensen deres fra uke 1? Det er to ulike spørsmål. Se tilbake på spørsmålet i innledningen om en økning fra 40 til 42 %.

**Vil dere undersøke mer?** Tenk dere at sensoren nærmer seg startpunktet fra motsatt side. Hvordan kunne slark i tannhjulene påvirket konklusjonen?

## Vis fram bevegelsen

Vis kilden, de to sveipene og nivåkurvene med pilen deres. Sammenlign anslag, kontroll og avvik med variasjonen dere fant. Hva har dere grunnlag for å si om lys, og hva kan dere si om elektrisk effekt?

**Til hver enkelt** · Hvordan kan en positiv målt endring være for liten til å trekke en konklusjon?

## Egne målinger {#opptak}

{{< include nett/_hjelp/lysfolger.md >}}

<details>
<summary>Om modellen og bildekilder</summary>

Bygger på [LEGO Education, Robot Arm H25](utstyr/dreiefot.md). Tilpasset og tegnet av Andrey Chesnokov, Brick Studio · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [LDraw-deler og lisenser](https://github.com/aacchhee/ev3-models/blob/main/ldraw/AUTHORS.md).

</details>
