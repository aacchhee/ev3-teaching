### Start med EV3

Bygg en liten slede som holder fargesensor 3 i fast høyde over bordet. Skyv den for hånd.

![](/_includes/robot/g2024/02-drain/rigg.svg){alt="Sleden leser kort i et nett med tre rader og fem kolonner. Et spørsmålstegn markerer et skjult midtpunkt." fig-align="center"}

1. Vis **reflektert lys** fra 3 i Brick Studio. Skyv sleden fra hvitt til svart papir.
2. Gjett hvor grått havner. Les samme kort på nytt. Hvor like ble tallene?

### Lag en tørr modell av dammen

- La fem gråtoner bety 1000, 1004, 1008, 1012 og 1016 mm. Mål hvert kort fem ganger. Bytt papir hvis to høyder er vanskelige å skille.
- Merk 3 × 5 punkter med 20 cm mellomrom på et bord. Det blir åtte ruter. Hver rute svarer til 1 m² på veien.
- Bytt kart med et annet lag. Mål de 15 hjørnene med sleden. La kortene midt i rutene ligge skjult.

::: {.details title="Til den som legger kartet"}

Bruk gjerne disse høydene i hjørnene, i mm.

~~~text
1016  1004  1000  1008  1016
1016  1012  1004  1008  1016
1016  1016  1012  1016  1016
~~~

Tegn to mulige kart med åtte midtpunkter hver. Bruk bare de fem høydene. La nabomidtpunkter avvike med høyst 4 mm. Med vannstand 1008 mm skal ett kart gi høyst 8 liter, det andre mer. Regn 1 liter per mm dybde per rute.

Vis begge forslagene. Velg ett i hemmelighet og dekk til midtkortene. Læreren kan legge kartet hvis dere er alene.

:::

**Klar for Python?** Skriv de 15 høydene i tre rader. Merk av punktene under 1008 mm.

**Før neste økt.** Lagre programmet i Brick Studio og behold rådataene. Hent eventuelle CSV-filer fra EV3 via Bluetooth. Bytt roller.

[Gå videre til Python](#drain-code)
