# Merker og smuss

**Hvordan kan bilen skille et ekte merke fra en flekk på papiret?**

En LEGO-bil kjører over en papirstripe og teller brede, svarte merker. En smal strek av smuss kan være like mørk som et merke, og da teller bilen én for mye. Dere skal lage en regel som overser smusset uten å miste noen merker. Til slutt prøver dere regelen på et nytt ark.

::: {.nett}
[Velg prosjekt](valg.md) · [Bilen og hjulprøven](utstyr/bil.md) · [Øvingsark](ark/merker_og_smuss.pdf)
:::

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

::: {.nett}
Alt skjer her på siden. Klikk i et kodevindu og trykk **Shift + Enter**. Eksempelmålinger ligger klare, så dere kan gå rett til uka dere jobber med.

Vil dere heller jobbe på egen maskin? [Last ned hele prosjektet](pakker/merker_og_smuss.zip). Der ligger de samme oppgavene som Jupyter-notatbok og som vanlige Python-filer.
:::
::: {.maskin}
Klikk i en kodecelle og trykk **Shift + Enter**. Eksempelmålinger følger med, så dere kan gå rett til uka dere jobber med.
:::

### Egne målinger {#opptak}

Vent med dette til bilen er klar.

1. **Bygg** [bilen med fargesensoren ned](https://aacchhee.github.io/brickstudio/?view=guides&robot=driving-base&lang=nb) og gjør [hjulprøven](utstyr/bil.md). Skriv ut [øvingsarket](ark/merker_og_smuss.pdf) og tape det fast. Sjekk at sensoren skiller lyst papir fra svart.
2. **Ta opp ett spor.** Sett bilen slik at lysflekken er 12 mm før nullmerket. Åpne [robotprogrammet](robot/merker_og_smuss.py) i Brick Studio. Velg **Registrer data** og så **Kjør kode og registrer**. Kall opptaket av det rene sporet `ren` og velg [**Send til prosjektet**]{.nett}[**Lagre CSV**. Legg fila i mappa `opptak`]{.maskin}. Gjør det samme med det andre sporet og kall det `smuss`. Vent med det nye arket til uke 6. Der heter opptakene `ny_ren` og `ny_smuss`.
3. **Skriv inn målene.** Fyll inn hjulomkretsen i mm. Endre `start_mm` hvis lysflekken startet et annet sted. Bytt `egne=False` til `egne=True` og kjør cellen. Nå bruker alle ukene målingene deres.

::: {#egne .ukekode prosjekt="merker_og_smuss" program="maalinger"}
:::

<details>
<summary>Hvis et spor ikke vil være med</summary>

- Bilen må kjøre hele sporet fra 0 til 240 mm. Kontroller sluttmerket med linjal.
- Sier programmet at det er hull langs arket, har bilen hoppet over mer enn 4 mm mellom to målinger. Sjekk at verken hjulene eller arket glir, og kjør på nytt.

Med `egne=False` er dere tilbake til eksempelmålingene. Skriv på figurene hvilke målinger som er simulerte.

</details>

## Uke 4 · Hvor ligger de ekte merkene?

**Lag en oversikt over merkene som bilen skal finne.** Dere trenger både antallet og plasseringen. Ellers kan det være vanskelig å oppdage om en flekk har tatt plassen til et ekte merke i tellingen.

### Følg samme sted på to spor

Programmet gjør hjulvinklene om til mm langs arket. Da kan dere finne samme sted på det rene sporet og på sporet med smuss. Eksemplet følger de to sporene på [øvingsarket](ark/merker_og_smuss.pdf).

::: {#python-4 .ukekode prosjekt="merker_og_smuss" program="uke4"}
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

::: {#python-5 .ukekode prosjekt="merker_og_smuss" program="uke5"}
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

Skriv inn verdiene dere valgte for `steg`, `terskel`, `r` og `h`. Sett nå `kontroll = True` for å lese opptakene av det nye arket. Bruk det rene sporet på **det nye arket** som referanse. Koble treff til merker på samme måte som i uke 5.

::: {#python-6 .ukekode prosjekt="merker_og_smuss" program="uke6"}
:::

Før opp avviket i mm for hvert par som treffets midtpunkt minus merkets midtpunkt. Hvor mye skilte hvert av de to feiltallene seg fra det dere ventet? Pek ut på kurven hvor regelen eventuelt sviktet.

**Vil dere prøve et grovere gitter?** Doble avstanden mellom punktene. Hvordan må $\Delta\tau$ endres for å beholde samme $r$ når $\kappa$ ligger fast?

## Vis hvordan bilen teller

Si om målingene er egne eller simulerte. Vis kurvene som fikk dere til å velge regelen. Bruk anslaget og kontrolltabellen til å forklare hvilke merker som var vanskeligst å finne.

**Til hver enkelt** · Kan riktig antall treff skjule to ulike feil?

<details>
<summary>Om modellen og bildekilder</summary>

Bygger på [LEGO Education, Robot Educator](utstyr/bil.md). Tilpasset og tegnet av Andrey Chesnokov, Brick Studio · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [LDraw-deler og lisenser](https://github.com/aacchhee/ev3-models/blob/main/ldraw/AUTHORS.md).

</details>
