# Én dreiefot, to måter å måle på

[Prosjektvalg](../valg.md) · [Opptak og CSV](../data.md)

På [lysfølgeren](../lysfolger.md) sitter sensoren på den bevegelige armen. På [sorteringskarusellen](../sorteringskarusell.md) står sensoren stille mens brikkene dreier forbi. Velg oppsettet som passer til det dere vil måle.

## Lysfølger · Hvor peker sensoren?

~~~text
                lys fra bordlampe
                  ↙
          [øye 3] ↕ β  vippeledd B
              │
         dreiefot C ↔ α       1 nullbryter
         ─────────────────    klossen står i ro
~~~

Finn fram en bordlampe, en gradskive og tape. Sett fargesensoren på 3 til **omgivelseslys**. Dreiefoten på C svinger mot høyre og venstre. Vippeleddet på B retter sensoren opp eller ned.

### Finn null og mål forholdet mellom vinklene

1. Merk av rett fram og vannrett. Nullbryteren på 1 gir et fast punkt hver gang foten svinger tilbake. Mål hvor langt det er fra bryteren til rett fram.
2. Les av begge motortellerne når sensoren peker rett fram og ligger vannrett. Skriv ned disse nullverdiene.
3. Prøv én akse om gangen. Bruk gradskiva til å finne hvor mange motorgrader som svarer til én grad på armen. Øker eller minker telleren i den retningen dere har valgt som positiv?

For å finne vinkelen på armen trekker dere nullverdien fra motortelleren og deler på forholdet dere målte. Ta med fortegnet. Prøv regnestykket på en vinkel dere kan lese av på gradskiva.

### Følger lystoppen med lampa?

Sjekk at ledningene ligger fritt og at bevegelsen holder seg innenfor stopperne. Kjør det automatiske sveipet langs én akse. La motoren flytte hodet mellom punktene. Ta opp begge motorvinklene og lysstyrken samtidig.

- Vent til avlesningen er stabil ved hvert stopp. Sjekk at sensoren peker dit dere ventet.
- Flytt lampa og gjenta sveipet. Hvor er toppen nå? Hvis kurven er flat eller måleren går i metning, endrer dere avstanden eller skjermer for sidelys med svart papir.
- Merk av lampas plass og la den stå der. Unngå å kaste skygge på sensoren. Kjør til samme vinkel fra begge sider. Hvor stor forskjell gir slarken?

## Sorteringskarusell · Hvilken plass står under sensoren?

~~~text
           fast fargesensor 3
                    ↓
        11         [0]         1    ← fast nullmerke ved 0
          ╲         │         ╱
             skive på motor C
~~~

Fest [tolvdelingen](../ark/sorteringskarusell.pdf) på lett kartong med fire avtakbare festeputer. Bruk en skive på 144 mm i diameter. Sett en fast peker ved null og plasser lysflekken 56 mm fra sentrum.

**Sjekk at skiva kan dreie fritt med strømmen av.** Foten til karusellen har akselstøtten fra robotarmen, men mangler stopperen som begrenser svingen på armen. Den opprinnelige robotarmen kan ikke gå hele runder. Rett opp skjevheter og fest løse brikker før dere starter.

### Sjekk ett felt, så en hel runde

Med 12 tenner mot 36 gir 90 motorgrader 30 grader på skiva, akkurat ett felt. Hvilket felt kommer etter 0 når telleren øker, 1 eller 11?

Noter fortegnet og sammenlign vinkelen med plassnummeret ved alle tolv stopp. Treffer dere fortsatt null etter flere runder? Stans hvis skiva forskyver seg.

### Hva ser sensoren på en tom plass?

Legg på og ta av brikker mens skiva står stille. Fordel åtte brikker på de tolv plassene. På bordet kan dere bruke fargede papirlapper.

Velg **farge-ID på 3**. Noter hvilken kode dere får for hver farge og for de fire tomme plassene. Skriv `ukjent` hvis dere er usikre på en avlesning.

<details>
<summary>Deler og byggeveiledninger for lysfølgeren og karusellen</summary>

Begge oppsettene bygger på [Robot Arm H25, trinn 1–78](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/robot-arm/BUILD.md) fra LEGO Education, tegnet av Brick Studio med LDraw. Sammenlign trinn 27–30 og nullprøven i trinn 78 med skissen for deres prosjekt.

- **Lysfølgeren** bruker ett 45544-sett, to motorer, én fargesensor, én trykksensor og fire ledninger. Festet med vippeledd bruker i tillegg tre vinkelbjelker 32526 og fire tannhjul 3649 med 40 tenner. Andre fester må gi samme to vinkler.
- **Karusellen** bruker dreiefoten fra ett 45544-sett, én motor, én fargesensor og to ledninger. Bygg åtte brikker etter LEGO Educations [Color Sorter, trinn 1–8](https://github.com/aacchhee/ev3-models/blob/main/cad/rovers/geometry/models/color-sorter/BUILD.md). Til tolv brikker trenger dere åtte ekstra bjelker 32523.

</details>
