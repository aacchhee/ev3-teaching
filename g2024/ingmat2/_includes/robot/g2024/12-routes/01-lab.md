### Start med EV3

Bygg en vogn med to drivhjul og fargesensor 3 vendt ned. Teip én bred mørk stoppstripe på lyst gulv.

![](/_includes/robot/g2024/12-routes/rigg.svg){alt="En vogn med sensor 3 kjører mot en mørk stripe. Én etappe er 45 cm." fig-align="center"}

1. Slå av motorpådraget. Vis **reflektert lys** i Brick Studio. Skyv vogna fra gulv til teip. Velg et tall som skiller dem.
2. Sett vogna 45 cm unna. Kjør rolig til mørkt felt med egen tidsstopp. Klarer den å stoppe på stripa?

### Ett strekk er nok

~~~text
 0 ── 1    2 ── 3
 │    │    │    │
 4 ── 5 ── 6 ── 7
 │    │    │    │
 8 ── 9   10 ── 11
~~~

Alle kanter går begge veier. Tilbudene er **1–2** og **9–10**. Start vendt fra 0 mot 1. Bruk en brikke på kartet og kjør samme strekk om igjen, eller teip hele kartet med 45 cm mellom kryssene og 30 cm fri kant.

- Mål tre rette etapper. Ta med tiden for å sette sensoren tilbake på lyst felt.
- Mål tre retningsskifter med en mal. Dere kan løfte vogna når den står. Tell bare **ekstra** tid ved sving.

**Klar for Python?** Oppgi sekunder per etappe og tillegg per sving. Hva koster to etapper og én sving?

**Før neste økt.** Lagre programmet i Brick Studio og behold rådataene. Hent eventuelle CSV-filer fra EV3 via Bluetooth. Bytt roller.

[Gå videre til Python](#routes-code)
