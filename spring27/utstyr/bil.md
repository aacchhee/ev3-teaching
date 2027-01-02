# Robot Educator på gulvet

[Robot Educator i Brick Studio](https://aacchhee.github.io/brickstudio/?view=guides&robot=driving-base&lang=nb)

## Bygg og første måling

Bruk den samme kjørebasen med venstre motor på B og høyre på C. Trill bilen for hånd. Se etter kabel ved støttehjulet. Lad batteriet før dere monterer sensorene.

- Med ultralyd på 4 rygger bilen bort fra veggen. Hold 1,2 m fri bak bilen. Begge tellerne skal gå ned. Velg millimeter på 4 og grader på B og C, 50 ms og 12 s. Bruk `A3.py` én gang per kombinasjon av pådrag og tid, og `B1b.py` to ganger fra samme merke.
- Med fargesensoren ned på 3 kjører bilen framover. Begge tellerne skal øke. Sjekk omtrent 8 mm klaring under sensorhuset og samme høyde over begge arkene. Begynn med lysflekken 12 mm før null. Bruk `B1a.py` med reflektert lys på 3 og grader på B og C, 25 ms og 25 s. Lagre ett rent og ett tilsmusset spor per ark.

Last ned [A3.py](../kode/A3.py), [B1a.py](../kode/B1a.py) eller [B1b.py](../kode/B1b.py) og trykk **Åpne kode**. Kontroller portene. Velg **Kjør kode og registrer**. Start med midtknappen og avbryt med Tilbake. Lagre hele CSV-fila uendret. Velg egen fil i [måleveiledningen](../data.md). Gjenta ved manglende avlesninger. Bruk simulerte data hvis forsøket stopper.

## Oppsett

Hvor langt går bilen når et hjul dreier én gang rundt? Svaret gir dere en målestokk dere kan bruke både langs en papirstripe og på vei bort fra en vegg.

- I [Kjørelengde](../kjorelengde.md) og [Robotens fart](../robotens_fart.md) sammenligner dere hjulene med en ultralydsensor.
- I [Merker og smuss](../merker_og_smuss.md) bruker dere hjulene til å plassere hver lysmåling langs stripa.

Bruk ett LEGO Education 45544 med EV3, to store motorer, batteri og tre ledninger. Bygg [kjørebasen, trinn 1–65](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/BUILD.md) med klossen avslått. Se fra stålkula mot gaflene. Koble venstre hjul til B og høyre til C.

## Hjulprøven

1. Sett et merke på dekket. Trill bilen flere hele hjulomdreininger med vanlig last.
2. Del målt lengde i millimeter på antall omdreininger. Kall omkretsen dere finner for $O$.
3. Trill bilen i forsøksretningen. Øker begge tellerne, eller teller en av dem ned? Velg fortegn for hvert hjul slik at bevegelse langs banen gir positiv endring.

### Fra grader til millimeter

La $b$ og $c$ være endringene i grader med fortegnene dere fant. Gjennomsnittet forteller hvor mye hjulene har dreid. Del på 360 for å få omdreininger, og gang med omkretsen.

$$
s_h=O\frac{b+c}{720}.
$$

Hvis begge hjulene dreier en kvart omdreining og omkretsen er 160 mm, får vi 40 mm. Hva får dere med deres egne hjul? Hvis tellerne viser svært ulike endringer, sjekk om bilen svinger.

## Kjørelengde og fart · Bort fra veggen

~~~text
bred vegg |    <))) ultralyd 4 [front | B og C | kule]   → fri ryggestrekning
          |<------- avstand i mm ------>                 målebånd langs banen
~~~

Monter [ultralydmodulen foran](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/ultrasonic/BUILD.md) og koble den til 4. Bruk flatt gulv, målebånd og tape. Sett fronten rett mot en bred, hard vegg. Merk et fast punkt på bilen.

**Sjekk ekkoet i ro.** Mål avstanden til veggen, flytt bilen 100 mm og mål igjen. Sammenlign endringen med målebåndet. Får dere sprang i avstanden, se etter skrå flater eller hindringer som kan sende ekkoet feil vei.

**Prøv en kort tur.** Bilen rygger bort fra veggen. Hold banen tom og sett av plass til bremsingen. Ta opp avstand og begge motorvinkler fra før start til etter full stans. Øker avstanden mens begge hjulene ruller? Bruk samme underlag og stoppmåte på alle turene.

## Merker og smuss · Langs papirstripa

~~~text
       [ B     C ] → kjører langs ett spor
             3 ↓
papir  0 mm ──────████────·────████────── 240 mm
~~~

Monter [fargesensoren med øyet ned](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/color-down/BUILD.md) og koble den til 3. Fest det hvite, matte papiret med tape langs kantene. Legg til papir i begge ender så bilen får plass til å kjøre inn og ut av sporet.

1. Plasser lysflekken midt i sporet med fri sikt under sensoren. Velg **reflektert lys** og hold høyden fast. Kan dere skille hvitt papir, et bredt svart felt og en smal strek?
2. Registrer lyset og begge hjulvinklene. Finn kjørelengden med hjulprøven. Trekk fra lengden bilen har kjørt når lysflekken når nullmerket.
3. Bruk linjal til å sjekke at sluttmerket havner ved 240 mm. Hvis papiret glir, fest det bedre. Hvis en smal strek faller mellom målingene, prøv en langsommere tur. Å fylle store hull i etterkant kan gi falske treff.

[Velg prosjekt](../valg.md) · [Opptak og CSV](../data.md)

<details>
<summary>Om kjørebasen og kildene</summary>

Kjørebasen og sensorfestene bygger på LEGO Educations Robot Educator. Brick Studio har tegnet dem på nytt med LDraw.

</details>
