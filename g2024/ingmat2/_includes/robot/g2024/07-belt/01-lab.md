### Start med EV3

Bygg en føring på bordet med fargesensor 3 over en lang papirstripe. Trekk papiret for hånd.

![](/_includes/robot/g2024/07-belt/rigg.svg){alt="To svarte referansemerker med en grå etikett imellom passerer under en fast sensor." fig-align="center"}

1. Vis **reflektert lys** i Brick Studio. Trekk en svart strek under sensoren. Se hva som skjer når dere trekker raskere.
2. Mål hvitt og svart. Lagre tid og lys i én kort logg. Kan dere finne streken i filen?

### Gjør en etikett klar

- Lag to svarte merker, 14 mm brede, med 24 cm mellom sentrene. Lag en grå flekk med en mørk, smal topp mellom dem. La det være hvitt rundt hvert merke.
- Regn om refleksjon til mørkhet med formelen under. Sikt mot 0,75–0,90 i toppen og over 0,95 i merkene.
- Trekk jevnt ved ca. 2 og 4 cm/s. Sikt mot 20 målinger/s. Senk farten hvis et merke gir færre enn tre sammenhengende målinger.

$$u=(R_{\rm lys}-R)/(R_{\rm lys}-R_{\rm svart})$$

**Klar for Python?** Finn to svarte merker og én grå topp i hver logg. Alarmgrensen er 0,7. Bare den grå flekken teller.

**Før neste økt.** Lagre programmet i Brick Studio og behold rådataene. Hent eventuelle CSV-filer fra EV3 via Bluetooth. Bytt roller.

[Gå videre til Python](#belt-code)
