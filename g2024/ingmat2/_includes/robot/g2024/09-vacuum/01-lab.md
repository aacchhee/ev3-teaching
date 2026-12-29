### Start med EV3

Bygg en kontrollpult med trykksensor 1 og en holder til fargesensor 3. La motorene være av. Lampen spiller rollen som motor.

![](/_includes/robot/g2024/09-vacuum/rigg.svg){alt="En knapp viser full beholder. Et mørkt kort viser skittent gulv. Begge er koblet til en EV3 med statuslys." fig-align="center"}

1. Få lyset til å skifte i Brick Studio når dere trykker på 1. Slipp. Hva skjer?
2. Vis målt lys fra 3. Finn et skille mellom lyst og mørkt kort.

### Spill en situasjon

| Tegn | Hva betyr sann? | Hvordan velger dere? |
|:--|:--|:--|
| $B$ | Nok strøm | Testverdi |
| $F$ | Full beholder | Hold 1 inne |
| $P$ | Person i rommet | Venstre knapp bytter verdi |
| $D$ | Dyr i rommet | Testverdi |
| $S$ | Skittent gulv | Mørkt kort på 3 |

**Klar for Python?** Lag $B=F=S=1$, $P=D=0$. Lagre alle fem ved ett trykk på midtknappen. Hvilken beskjed bør pulten gi?

**Før neste økt.** Lagre programmet i Brick Studio og behold rådataene. Hent eventuelle CSV-filer fra EV3 via Bluetooth. Bytt roller.

[Gå videre til Python](#vacuum-code)
