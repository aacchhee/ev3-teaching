# Kjørelengde

**Bilen stopper litt før merket på gulvet. Bør motorene jobbe hardere eller litt lenger?**

En LEGO-bil rygger bort fra en vegg og stopper. Dere bestemmer hvor hardt motorene jobber og hvor lenge. Etter tre uker skal dere kunne velge en innstilling dere aldri har prøvd, og si på forhånd hvor mange millimeter bilen kommer til å kjøre.

::: {.nett}
[Velg prosjekt](valg.md) · [Bilen og hjulprøven](utstyr/bil.md)
:::

![Kjørebase med to runde ultralydøyne foran mellom hjulene](bilder/avstand.png)
*Ultralydsensoren foran måler avstanden til veggen mens bilen rygger bort fra den.*

## Før dere begynner

**Målingen.** Hvor hardt motorene jobber, kaller vi **pådrag**. Det oppgis i prosent av full styrke. En ultralydsensor foran på bilen måler avstanden til veggen. Starter bilen 300 mm fra veggen og stopper ved 435 mm, har den kjørt 135 mm. To turer med samme innstilling gir ikke helt samme svar. Tre like turer i eksempeldataene ga 135, 128 og 129 mm.

**Matematikken.** Kjørelengden avhenger av to ting samtidig, pådraget $p$ og kjøretiden $t$. Derfor er den en funksjon av to variabler, $s(p,t)$. Vi kjenner den bare der vi har målt. Her er kjørelengdene i mm. Tallet i midten er gjennomsnittet av de tre like turene.

| | $p=25$ % | $p=35$ % | $p=45$ % |
| --- | ---: | ---: | ---: |
| $t$ = 0,8 s | 74 | 100 | 127 |
| $t$ = 1,0 s | 92 | 131 | 166 |
| $t$ = 1,2 s | 115 | 158 | 204 |

Bortover i tabellen endrer vi bare pådraget. I den øverste raden kjører bilen 26 mm lenger når pådraget øker fra 25 til 35 %. Det er 2,6 mm per prosentpoeng. Nedover endrer vi bare tiden. Slike stigninger i én retning om gangen heter **partiellderiverte**. Med to av dem kan dere anslå en tur som mangler i tabellen.

| Uke | Spørsmål | Matematikk |
| ---- | ----------- | ------------ |
| 1 | Hvor likt kjører bilen fra tur til tur? | Gjennomsnitt og variasjon |
| 2 | Hva gir mest utslag på kjørelengden? | Snitt og partiellderiverte |
| 3 | Hvor stopper bilen på neste tur? | Tangentplan |

## Kom i gang

::: {.nett}
Alt skjer her på siden. Klikk i et kodevindu og trykk **Shift + Enter**. Eksempelmålinger ligger klare, så dere kan gå rett til uka dere jobber med.

Vil dere heller jobbe på egen maskin? [Last ned hele prosjektet](pakker/kjorelengde.zip). Der ligger de samme oppgavene som Jupyter-notatbok og som vanlige Python-filer.
:::
::: {.maskin}
Klikk i en kodecelle og trykk **Shift + Enter**. Eksempelmålinger følger med, så dere kan gå rett til uka dere jobber med.
:::

### Egne målinger {#opptak}

Vent med dette til bilen er klar.

1. **Bygg** [bilen med ultralyd foran](https://aacchhee.github.io/brickstudio/?view=guides&robot=driving-base&lang=nb). Gjør [hjulprøven og ekkosjekken](utstyr/bil.md). Fronten skal vende mot veggen, med fri bane bak.
2. **Ta opp én tur.** Åpne [robotprogrammet](robot/kjorelengde.py) i Brick Studio. Skriv inn pådrag fra 15 til 25 % og kjøretid fra 1 til 2 s. Velg **Registrer data** og så **Kjør kode og registrer**. Etter turen kaller dere opptaket `tur1` og velger [**Send til prosjektet**]{.nett}[**Lagre CSV**. Legg fila i mappa `opptak`]{.maskin}. Gjør det samme for hver tur.
3. **Skriv inn målene.** Fyll inn hjulomkretsen og hvor langt bilen flyttet seg ifølge målebåndet, begge i mm. La `None` stå for turer dere ikke har tatt ennå. Bytt `egne=False` til `egne=True` og kjør cellen. Nå bruker alle ukene målingene deres.

::: {#egne .ukekode prosjekt="kjorelengde" program="maalinger"}
:::

<details>
<summary>Hvis en tur ikke vil være med</summary>

- Hele turen må være med, fra bilen står stille før start til den har stanset igjen.
- Bruk samme startmerke, underlag og stoppmåte på alle turene.
- Viser sensoren 2550 mm, mangler ekkoet. Sjekk at veggen er hard og rett, og kjør turen på nytt.

Med `egne=False` er dere tilbake til eksempelmålingene. Skriv på figurene hvilke målinger som er simulerte.

</details>

## Uke 1 · Hvor likt kjører bilen fra tur til tur?

**Finn ut hvor stor forskjell det kan bli selv med samme innstilling.** Sammenlign først tre måter å måle én tur på. Se så hvor likt bilen kjører når dere gjentar turen.

### Fra full stans til full stans

Ta med hele bremsestrekningen. Bruk én tur til å regne ut kjørelengden for hånd og sammenlign med utskriften.

| Mål | Slik finner dere lengden i mm |
| --- | --- |
| Ultralyd | Trekk startavstanden fra sluttavstanden, $s=d_{\text{slutt}}-d_{\text{start}}$. |
| Hjul | Finn gjennomsnittlig antall omdreininger for de to hjulene og gang med omkretsen. Bruk [hjulprøven](utstyr/bil.md). |
| Målebånd | Les hvor langt det samme punktet på bilen har flyttet seg langs banen. |

Eksemplet har elleve simulerte turer.

::: {#python-1 .ukekode prosjekt="kjorelengde" program="uke1"}
:::

Finn `tur1` i utskriften. Der står avstanden til veggen ved start og slutt, og kjørelengden fra ultralyd. Hvordan henger de tre tallene sammen?

Begge hjulene teller ned når bilen rygger. Derfor står det et minustegn foran omkretsen i Python. Hva ville dere sjekket først hvis bare ett av de tre målene skilte seg ut?

### Finn turene som hører sammen

Vi bruker $p$ for størrelsen på pådraget i prosent og $t$ for planlagt kjøretid i sekunder. Tiden for siste avlesning kan være lengre enn $t$. Hvorfor?

1. Finn tre jevnt fordelte pådrag og tre jevnt fordelte tider i simuleringen. Ved egne målinger velger dere tre jevnt fordelte verdier langs hver akse og bruker alle ni kombinasjonene fra samme merke.
2. Finn midtkombinasjonen. Den skal være med minst tre ganger. Ved egne målinger trenger dere altså minst to ekstra turer.
3. Sammenlign ultralydmålingene for disse turene. Regn ut spennet ved å trekke den korteste kjørelengden fra den lengste.

**Behold tabellen med alle tre mål og spennet i mm.** I uke 3 skal dere se om feilen i en forutsigelse er stor i forhold til dette spennet.

## Uke 2 · Hva gir mest utslag på kjørelengden?

**Velg hvordan dere ville justert bilen ved merket på gulvet.** Dere kan enten øke pådraget med fem prosentpoeng eller forlenge kjøretiden med 0,1 s. Hvor mange ekstra millimeter venter dere i hvert tilfelle?

### Se på ett snitt om gangen

Flaten viser kjørelengden $s(p,t)$ fra ultralyd. Finn tabellen med tre rader og tre kolonner. Sjekk at midtverdien er gjennomsnittet av gjentakelsene fra uke 1.

::: {#python-2 .ukekode prosjekt="kjorelengde" program="uke2"}
:::

Start med `fast_tid = True`. Finn igjen punktene fra snittet i midterste rad. Lagre figuren. Bytt til `fast_tid = False` og kjør igjen. Hva står nå på den vannrette aksen, og hvilken verdi holdes fast? Finn dette snittet i tabellen og lagre det også.

### Regn om begge forslagene til millimeter

Bruk «Partiellderiverte» i Felles. Trekk første kjørelengde fra siste i hvert snitt og del på forskjellen mellom de tilhørende innstillingene.

- Langs midterste rad får dere et anslag for $s_p$ i mm per prosentpoeng.
- Langs midterste kolonne får dere et anslag for $s_t$ i mm/s.

Gang hver stigning med den foreslåtte endringen i riktig enhet. Hvilken justering ville dere valgt hvis det bare manglet noen få millimeter?

**Ta med begge snittene**, stigningene med enheter og begrunnelsen for valget. Nå har dere det dere trenger for å kombinere endringene.

## Uke 3 · Hvor stopper bilen på neste tur?

**Forutsi kjørelengden ved en ny kombinasjon og prøv anslaget på to turer.** To forsøk gir dere en mulighet til å se om bilen bommer omtrent like mye begge gangene.

### Før dere åpner kontrollen

Bruk gjennomsnittet i midten av tabellen som $s_0$. I simuleringen går dere fra 35 % i 1,0 s til 40 % i 1,1 s. Med egne data velger dere en ny kombinasjon nær midten og innenfor måleområdet. Kjør først med `kontroll = False` for å se tabellen.

::: {#python-3 .ukekode prosjekt="kjorelengde" program="uke3"}
:::

Finn endringene $\Delta p$ i prosentpoeng og $\Delta t$ i sekunder. Bruk [tangentplanet](tangent.md) og skriv ned anslaget i mm.

$$
s_{\text{anslag}}=s_0+s_p\Delta p+s_t\Delta t.
$$

### Var feilen større enn variasjonen mellom turene?

Sett nå `kontroll = True`. Eksemplet har to nye turer ved den valgte kombinasjonen. Har dere egne målinger, tar dere opp to nye turer og kaller dem `ny1` og `ny2`. Regn ut målt minus anslått kjørelengde for hver tur. Sammenlign fortegnene og størrelsen på avvikene med spennet fra uke 1.

Se også på forholdet mellom hjul, ultralyd og målebånd i den første serien. Kan dere skille hjulspinn fra feil i hjulomkretsen med disse målene?

**Vil dere prøve et annet utgangspunkt?** Velg et hjørne i tabellen og bruk ensidige differanser. Hvorfor kan det gi et annet anslag for den samme turen?

## Vis hvor bilen skulle stoppe

Vis måletabellen og flaten, og si om målingene er egne eller simulerte. Bruk de to snittene til å forklare anslaget og vis hvor bilen faktisk stanset på begge kontrollturene. Hva sier avvikene om hvor presist dere kan treffe et merke?

**Til hver enkelt** · Hvorfor kan dere ikke bare velge den største av de to deriverte?

<details>
<summary>Om modellen og bildekilder</summary>

Bygger på [LEGO Education, Robot Educator](utstyr/bil.md). Tilpasset og tegnet av Andrey Chesnokov, Brick Studio · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [LDraw-deler og lisenser](https://github.com/aacchhee/ev3-models/blob/main/ldraw/AUTHORS.md).

</details>
