# Fra regelen til en tabell

[Sorteringskarusell](sorteringskarusell.md) · [Ferje](ferje.md)

## Uke 11 · Finn raden der regelen svikter

Bruk 1 for sant (`True`) og 0 for usant (`False`). I Python betyr `and` at begge må være sanne, `or` at minst én må være sann, og `not` snur svaret. Python regner ut det i parentes først.

Et skap har to låser. La $p$ bety «øverste lås er åpen» og $q$ «nederste lås er åpen». En lampe skal lyse hvis nøyaktig én er åpen. Et forslag er `p or q`. Sjekk én rad før dere leser videre.

| $p$ | $q$ | Krav | Forslag |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 1 |

Siste rad er et moteksempel. Når begge låsene er åpne, tenner forslaget lampa. Hva sier kravet?

### Hvordan skriver vi en regel som passer til tabellen?

Les av **full disjunktiv normalform (DNF)** fra kravkolonnen.

1. Finn radene der kravet er 1.
2. Skriv ett uttrykk per slik rad. Bruk alle variablene én gang, sett «ikke» foran dem som har 0 og bind sammen med «og».
3. Knytt uttrykkene sammen med «eller».

For låsene gir dette $(\neg p\land q)\lor(p\land\neg q)$.

Lag deres egen tabell. Fyll ut kravkolonnen **før** dere leser av programmet. Ved tre variabler trenger dere åtte rader, fra 000 til 111. Ta vare på den første utskriften før dere retter linjen som starter med `return`. Behold innrykket.

## Uke 12 · Les radene og kolonnene hver for seg

I «Felles start» hadde dere filer og lesere. Nå setter dere tilstandene nedover og handlingene bortover. Skriv målet i en rute hvis handlingen er lovlig. Bruk en strek ellers. Et mål som heter 0 er et faktisk mål.

- $\forall s\,\exists a\,L(s,a)$ betyr at hver tilstand har minst én lovlig handling. Let etter en **rad** med bare streker. En slik rad motbeviser påstanden.
- $\exists a\,\forall s\,L(s,a)$ betyr at én og samme handling virker fra alle tilstander. Let etter en **kolonne** helt uten streker. Hvis dere svarer nei, må dere vise en sperre i hver kolonne.

Tegn en pil fra radens navn til hvert mål i raden. Skriv handlingen ved pila. Ta vare på grafen til [søket i uke 14](sok.md).
