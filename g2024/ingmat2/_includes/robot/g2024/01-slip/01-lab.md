### Første gang med EV3?

Fest fargesensor 3 i en liten LEGO-bro, med øyet ned mot hvitt papir. Åpne Brick Studio. Prøv **når programmet starter → skriv tall → vent 5 sekunder**. I tallfeltet legger dere **reflektert lys på 3**. Kjør på EV3. Gjett hva som skjer med mørk teip og prøv igjen.

### Start med EV3

Bygg en vogn med støttehjul og to drivhjul, ett rett på motor B og ett på C. Fest ultralydsensoren på 4 bak på vogna, vendt mot en bred vegg.

![](/_includes/robot/g2024/01-slip/rigg.svg){alt="Vegg bak vogna. Sensor 4 ser bakover mens hjul B og C kjører framover." fig-align="center"}

1. Sett vogna 30 cm fra veggen. La motorene være av.
2. Vis **avstand på 4 i mm** med skriveklossen i Brick Studio. Trill vogna 10 cm fram for hånd. Kjør programmet på nytt.
3. Prøv også **grader dreid** på B og C. Hvilke tall vokser? Snu fortegnet i regningen hvis et hjul teller nedover.

### Første tur med motor

- Rydd en bane på 1 × 2 m. Sjekk hjulretningen i lufta. Start med lavt pådrag og automatisk stopp etter 0,7 s.
- Trill tre hele hjulrunder med last. Del strekningen på tre for å finne omkretsen $C$ i mm. Marker start på gulvet.
- Logg tid, pådrag, begge hjulvinklene og avstand fra før start til etter stopp. Marker motorstart. Hent én CSV-fil via Bluetooth.

::: {.details title="Sjekk målingene før dere kjører flere turer"}

Bruk målebånd ved start og slutt. Prøv flere avstander. Forkast ekko utenfor kalibrert område og undersøk hopp. La bare én ultralydsensor sende om gangen. Sikt mot 50 ms mellom målingene. Bruk tidsstemplene fra EV3.

:::

**Klar for Python?** Finn én rad ved start og én 0,4 s senere. Kan dere anslå hvor langt vogna kom på to måter?

**Før neste økt.** Lagre programmet i Brick Studio og behold rådataene. Hent eventuelle CSV-filer fra EV3 via Bluetooth. Bytt roller.

[Gå videre til Python](#slip-code)
