### Start med EV3

Bygg en port med statuslyset på EV3, trykksensor på 1 og fargesensor på 3. Bygg en føring til en papirstripe.

![](/_includes/robot/g2024/06-heat/rigg.svg){alt="Ni felt på en stripe. Ett mørkt felt viser hvor delen ble varmet. En trykksensor bekrefter lesingen." fig-align="center"}

1. Lag rødt lys ved start i Brick Studio. Trykk og slipp bryteren. Får dere grønt lys?
2. Skyv lyst og mørkt papir under 3. Finn et tall som skiller dem. Ingen deler skal varmes opp.

### Les hvor den varme flekken ligger

- Merk ni felt med 3 cm mellom sentrene. Ett av de sju indre feltene er mørkt. Endene er lyse.
- Les alle ni i ro. Bekreft hvert felt med trykk og slipp. Lagre nummeret til det mørke feltet, talt fra 0.
- Prøv en mørk ende, ingen og to mørke felt. Alle tre feil skal holde porten rød.

**Klar for Python?** Les en gyldig stripe. I modellen betyr mørkt 100 °C og lyst 20 °C. Hvilket felt er varmest?

**Før neste økt.** Lagre programmet i Brick Studio og behold rådataene. Hent eventuelle CSV-filer fra EV3 via Bluetooth. Bytt roller.

[Gå videre til Python](#heat-code)
