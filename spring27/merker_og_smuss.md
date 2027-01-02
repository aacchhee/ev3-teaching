# Merker og smuss

[Robot Educator i Brick Studio](https://aacchhee.github.io/brickstudio/?view=guides&robot=driving-base&lang=nb)

**Hvordan kan bilen skille et ekte merke fra en flekk på papiret?**

En LEGO-bil kjører over en papirstripe og teller brede, svarte merker. En smal strek av smuss kan være like mørk som et merke, og da teller bilen én for mye. Dere skal lage en regel som overser smusset uten å miste noen merker. Til slutt prøver dere regelen på et nytt ark.

[Velg prosjekt](valg.md) · [Bil og skisse](utstyr/bil.md) · [Øvingsark](ark/merker_og_smuss.pdf) · <a href="notatboker/merker_og_smuss.ipynb" download>Jupyter-notatbok</a> · [Kjør og mål](data.md)

![Fargesensor på høyre side foran hjulet, rett over en stripet prøve](bilder/stripe.png)
*Sensoren foran hjulet leser ett spor om gangen. Høyden over papiret må være den samme over begge sporene.*

## Før dere begynner

**Målingen.** Fargesensoren under bilen lyser på papiret og måler hvor mye lys som kommer tilbake. I eksempeldataene gir hvitt papir rundt 76 % og svart rundt 8 %. Hjulene måler hvor langt bilen har kommet, så hver lysverdi får et sted i millimeter. Bilen teller et merke når verdiene ligger under en grense dere velger, en **terskel**.

**Matematikken.** Smusset er smalt, og merkene er brede. Det kan vi utnytte ved å **glatte** målingene. Da flytter vi hver verdi $M$ et stykke mot naboene $V$ og $H$.

$$
M_{\text{ny}}=M+\tfrac14\,(V-2M+H)
$$

En smal strek med verdiene 80, 10, 80 får ny midtverdi $10+\tfrac14\,(80-20+80)=45$. Midt i et bredt merke er alle tre verdiene 10, og der skjer det ingenting. Streken blekner altså mye raskere enn merket.

Regelen er ett tidssteg i **varmeligningen** $u_\tau=\kappa u_{xx}$. Den beskriver hvordan varme jevner seg ut i en stav. Her er det lysverdiene som jevner seg ut. Glatter dere for lenge, flyter også to nabomerker sammen.

| Uke | Spørsmål | Matematikk |
| ---- | ----------- | ------------ |
| 4 | Hvor ligger de ekte merkene? | Jevnt rutenett |
| 5 | Hvor mye kan dere glatte uten å miste et merke? | Varmeligningen og Eulers metode |
| 6 | Virker regelen på et annet ark? | Kontroll mot nye målinger |

## Kom i gang

Hver uke har et eget kodevindu her på siden. Klikk i koden og trykk **Shift + Enter**. Dere kan gå rett til uka dere jobber med. Ta med egne valg fra forrige uke ved å skrive dem inn i det nye vinduet.

<details>
<summary>Egne striper · fra fire opptak til avstander langs arket</summary>

Bruk en [bil med fargesensor](utstyr/bil.md). Gjør hjulprøven og sjekk at sensoren skiller lyst papir fra svart ved samme høyde. Fest arket og bruk samme start for begge sporene.

**Én fil per spor**

Velg reflektert lys på 3 og grader på B og C. Ingen programvariabler trengs. Prøv 25 ms mellom målingene. Start før nullmerket og fortsett forbi 240 mm. Les det rene sporet først og sporet med smuss etterpå. Vent med de to opptakene av det nye arket til uke 6.

**Hvor er null på hvert spor?**

Sett `kilde = "egen"`. Oppgi målt hjulomkrets i `omkrets_mm` og sjekk `fortegn` for begge hjulene. Bruk +1 når telleren øker langs sporet og −1 når den avtar.

I `ark` står først et par for øvingsarket og så et par for det nye arket. Hvert par har det rene sporet først. Skriv for eksempel `("min fil.csv", 12)` for ett spor hvis lysflekken passerte nullmerket etter 12 mm kjøring.

**Sjekk måleavstanden**

Kontroller sluttmerket med linjal. Programmet slår sammen avlesninger fra samme sted. Er det mer enn 4 mm mellom målingene, kjør saktere og ta et nytt opptak. Hvis signalet har hull eller bilen er opptatt, behold råfilene og fortsett med `kilde = "sim"`. Merk kilden.

</details>

## Uke 4 · Hvor ligger de ekte merkene?

**Lag en oversikt over merkene som bilen skal finne.** Dere trenger både antallet og plasseringen. Ellers kan det være vanskelig å oppdage om en flekk har tatt plassen til et ekte merke i tellingen.

### Følg samme sted på to spor

I [eksempeldataene](kode/sim_merker_og_smuss.csv) er hjulvinklene allerede gjort om til mm. Finn samme sted i seriene `ren` og `smuss`. Har dere egne målinger, sjekk at nullmerkene stemmer overens før dere sammenligner.

Det simulerte opptaket følger de to sporene på [øvingsarket](ark/merker_og_smuss.pdf).

::: {#python-4 .ukekode prosjekt="merker_og_smuss"}
[Last ned merker_og_smuss.py](kode/merker_og_smuss.py){download="merker_og_smuss.py"}
:::

Den stiplede kurven viser det rene sporet. Prikkene viser sporet med smuss. Finn et sted der prikkene faller mens den stiplede kurven holder seg høyt. Hva ville bilen ha telt der?

Bruk «Hvordan lager jeg et jevnt rutenett?» i Matematikkverksted. Tegn reflektert lys mot sted med like stor avstand mellom punktene. Marker én smal strek og to brede nabomerker. Er det lyst papir på begge sider av merkene?

### Bestem midten av hvert merke

Bruk linjal til å finne midtpunktet i hvert bredt merke. Uten utstyr bruker dere grensene under «Ren stripe» i utskriften og sjekker mot øvingsarket. Hvis et merke begynner ved 14 mm og slutter ved 30 mm, ligger midten ved $(14+30)/2=22$ mm.

**Lagre de to kurvene og midtpunktene i mm.** Neste uke skal dere bruke disse plasseringene som referanse. Noter hvor nøyaktig dere mener dere kan bestemme midtpunktet.

## Uke 5 · Hvor mye kan dere glatte uten å miste et merke?

**Finn en regel som fjerner falske treff og samtidig bevarer de brede merkene.** Prøv den først på den smale streken og de to nabomerkene dere fant i uke 4.

### Hva gjør ett steg med en smal strek?

Velg tre nabomålinger med den smale streken i midten. Regn ut ny midtverdi for hånd med [varmemalen](varme.md). Hvordan bidrar det lyse papiret på hver side?

::: {#python-5 .ukekode prosjekt="merker_og_smuss" program="glatting"}
[Last ned glatting.py](kode/glatting.py){download="glatting.py"}
:::

Følg deretter forsøket med halvert tidssteg i malen. Sammenlign ved **lik diffusjonstid**. Les av den største forskjellen i prosentpoeng. I neste forsøk skal dere i stedet la glattingen virke lenger.

### Når teller programmet et treff?

Velg en `terskel` mellom mørkt og lyst. Hver sammenhengende rekke med verdier **under** terskelen teller som ett treff. Utskriften viser første og siste punkt på samme linje. To like tall betyr at bare ett punkt var under terskelen.

Prøv for eksempel `steg` lik 0, 2, 8 og 32. La de andre innstillingene stå. Følg den smale streken fra figur til figur. Hva skjer samtidig med det lyse feltet mellom de to nærmeste merkene?

### Tell to slags feil

Avtal en toleranse i mm ut fra hvor presist dere fant midtpunktene. Toleransen må være mindre enn halve avstanden mellom de to nærmeste midtpunktene. Bruk den samme toleransen for alle forsøkene.

1. Gå fra venstre mot høyre på den rene stripa. Finn nærmeste ledige treff innenfor toleransen rundt hvert merke. Bruk midten av treffet.
2. Sett strek mellom merke og treff. Hvert av dem får bare være med i ett par.
3. Tell **tapte merker** som står uten treff, og **falske treff** som står uten merke.

**Lag en tabell** med terskel, antall steg og begge feiltallene. Bruk tabellen og figuren med nabomerkene til å begrunne hvilken regel dere vil prøve på nytt papir.

## Uke 6 · Virker regelen på et annet ark?

**Nå skal dere undersøke om regelen holder når merkene flytter på seg.** Skriv ned `steg`, `terskel` og toleransen i mm. Behold alle tre uendret gjennom prøven.

### Forutsi hva bilen vil finne

Se på [det nye arket](ark/merker_og_smuss-ny.pdf). Hvilke merker tror dere bilen klarer å skille fra hverandre? Skriv ned forventet antall tapte merker og falske treff før dere tar nye målinger eller åpner kontrollen.

### Sammenlign med den nye referansen

Skriv inn verdiene dere valgte for `steg`, `terskel`, `r` og `h`. Sett nå `kontroll = True` for å lese [den nye serien](kode/sim_merker_og_smuss_kontroll.csv) eller egne opptak. Bruk det rene sporet på **det nye arket** som referanse. Koble treff til merker på samme måte som i uke 5.

::: {#python-6 .ukekode prosjekt="merker_og_smuss" program="nytt_ark"}
[Last ned nytt_ark.py](kode/nytt_ark.py){download="nytt_ark.py"}
:::

Før opp avviket i mm for hvert par som treffets midtpunkt minus merkets midtpunkt. Hvor mye skilte hvert av de to feiltallene seg fra det dere ventet? Pek ut på kurven hvor regelen eventuelt sviktet.

**Vil dere prøve et grovere gitter?** Doble avstanden mellom punktene. Hvordan må $\Delta\tau$ endres for å beholde samme $r$ når $\kappa$ ligger fast?

## Vis hvordan bilen teller

Vis datakilden og kurvene som fikk dere til å velge regelen. Bruk anslaget og kontrolltabellen til å forklare hvilke merker som var vanskeligst å finne.

**Til hver enkelt** · Kan riktig antall treff skjule to ulike feil?

## Egne målinger {#opptak}

{{< include nett/_hjelp/merker_og_smuss.md >}}

<details>
<summary>Om modellen og bildekilder</summary>

Bygger på [LEGO Education, Robot Educator](utstyr/bil.md). Tilpasset og tegnet av Andrey Chesnokov, Brick Studio · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [LDraw-deler og lisenser](https://github.com/aacchhee/ev3-models/blob/main/ldraw/AUTHORS.md).

</details>
