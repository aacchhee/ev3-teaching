# Robot Educator på gulvet

[Prosjektvalg](../valg.md) · [Opptak og CSV](../data.md)

Bruk ett LEGO Education 45544 med EV3, to store motorer, batteri og ledninger. Bygg [kjørebasen, trinn 1–65](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/BUILD.md) med klossen avslått. Se fra stålkula mot gaflene. Venstre hjul kobles til B, høyre til C. Velg ett tillegg nedenfor. Originalene er fra LEGO Education, tegnet på nytt av Brick Studio med LDraw.

**Felles hjulprøve.** Sett et merke på dekket, trill flere hele runder med vanlig last og del målt lengde på antall runder. Kall omkretsen $O$ i mm. Sjekk fortegnet på begge tellere i forsøksretningen. La $b,c$ være endringer i grader med positivt fortegn framover langs målebanen. Hjulenes anslag er $s_h=O(b+c)/720$. For eksempel gir to kvart omdreininger, én på hvert hjul, med $O=160$ mm en forflytning på 40 mm. Ved ulikt fortegn, korriger hver teller for seg. Ved stor forskjell, sjekk om bilen svinger.

## A3 og B1b

~~~text
bred vegg |    <))) ultralyd 4 [front | B og C | kule]   → fri ryggestrekning
          |<------- avstand i mm ------>                 målebånd langs banen
~~~

Bygg [standard ultralydmodul foran](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/ultrasonic/BUILD.md) på port 4. Bruk tre ledninger totalt, målebånd, tape og flatt gulv. Sett fronten rett mot en bred, hard vegg. Merk ett fast punkt på roboten. La ingen stå i banen. Roboten **rygger bort fra veggen**.

Sjekk i ro ved to kjente avstander. Flytt 100 mm og sammenlign endring i ekko og målebånd. Fjern skrå flater og hindringer ved hopp i ekkoet. Logg avstand og begge motorvinkler fra før start til etter full stans. Ta en kort prøve med god margin til enden av banen. Sjekk at avstanden øker og at begge hjulene følger med. Bruk samme underlag og stoppmåte på alle turene.

## B1a

~~~text
       [ B     C ] → kjører langs ett spor
             3 ↓
papir  0 mm ──────████────·────████────── 240 mm
~~~

Bygg [fargesensor ned](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/color-down/BUILD.md) på 3. Bruk tre ledninger totalt, hvitt matt papir, tape ved kantene og linjal. Legg til papir for innløp og utløp. Plasser lysflekken midt på sporet, med fri sikt under sensoren. Sammenlign hvitt, bredt svart og en smal strek i **reflektert lys**. Hold høyden fast.

Logg lys og begge vinkler. Bruk hjulprøven til å finne avstanden langs stripa. Trekk fra hjulposisjonen der lysflekken passerer nullmerket. Sjekk sluttmerket mot 240 mm. Hvis arket sklir eller en smal strek faller mellom målinger, fest det bedre og prøv et godkjent langsommere opptak. Ikke lag ekstra treff ved å fylle store hull.
