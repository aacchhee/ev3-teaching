# EV3 med Python

[Lysfølger i Brick Studio](https://aacchhee.github.io/brickstudio/?view=guides&robot=light-follower&lang=nb)

Hvilken vei svinger lysfølgeren når motoren går framover? Det kommer an på hvordan dere har bygd den. Prøv koden på en virtuell EV3 mens dere bygger. Etterpå kan dere sjekke hva som skjer på bordet.

## Les av lyset

Åpne [Brick Studio](https://aacchhee.github.io/brickstudio/?lang=nb) i en ny fane. Velg **Ny → Python**. Bytt ut hele programmet for hvert eksempel.

1. Under **Virtuell EV3 → Sensorverdier** velger dere port **3**. Sett **Omgivelseslys %** til **58**.
2. Lim inn de to linjene og velg **Simuler**.

~~~python
lys = robot.ambient(3)
print(lys)
~~~

Ser dere 58 på skjermen? Les første linje fra høyre. `robot.ambient(3)` spør fargesensoren på port 3 hvor mye lys den får. Med `=` gir vi svaret navnet `lys`. Det er en **variabel**. `print` viser verdien på skjermen.

Prøv med 65 under **Sensorverdier**. Når dere har bygd lysfølgeren, kan dere skygge for sensoren med hånda.

## Gjenta og velg

La oss si at 60 % er nok lys. Hva skriver roboten hvis den måler akkurat 60?

~~~python
grense = 60
for i in range(3):
    lys = robot.ambient(3)
    if lys >= grense:
        print("Nok lys")
    else:
        print("Snu litt")
    robot.wait(0.5)
~~~

- **Gjenta.** `for` starter en løkke. Med `range(3)` får `i` verdiene 0, 1 og 2. Alt som er rykket inn under `for`, skjer tre ganger.
- **Velg.** `if` spør om lyset er større enn eller lik grensen. Ved 60 eller mer får dere «Nok lys». Er tallet lavere, går programmet til `else`.
- **Vent.** `robot.wait(0.5)` gir en pause på et halvt sekund i hver runde. Bruk punktum i desimaltall.

Prøv med 59. «Snu litt» er en beskjed til dere. Hvordan får vi roboten til å snu seg selv?

## Hvilken vei går motoren?

På [lysfølgeren](utstyr/dreiefot.md) svinger motor **C** hodet fra side til side. Sensorene har nummer, motorene har bokstaver. Prøv først med **Simuler**.

~~~python
start = robot.degrees("C")
robot.motor_at("C", 30, "degrees", 15)
slutt = robot.degrees("C")
print(slutt - start)
~~~

Vi ber motoren dreie 30 grader med farten satt til 15 %. Telleren øker med 30 i simulatoren. Hva får dere hvis dere bytter `15` med `-15`?

**Når dere har bygd lysfølgeren,** kan dere prøve én kort bevegelse. Pek først ut hvilken vei dere tror hodet vil gå.

1. Slå av EV3 før dere kobler til motoren på C. Sjekk at hodet har plass til å svinge begge veier, og at ledningene ligger fritt.
2. Slå på EV3. Følg [oppskriften for Bluetooth](data.md#egne-målinger-i-nettleseren) og velg **Koble til EV3** i Brick Studio. Sett farten tilbake til 15 og velg **Sjekk**. Da blir programmet kontrollert uten at motoren starter.
3. Hold fingrene unna tannhjulene og ha **Tilbake** på EV3 innen rekkevidde for å stoppe. Velg **Kjør på roboten** én gang.

Gikk hodet den veien dere ventet? Mål med gradskive. Tannhjulene kan gi hodet en annen vinkel enn motoren.

## Hva kan vi lese av?

Prøv én linje om gangen i Brick Studio. Sjekk portene mot [utstyrsskissene](valg.md).

| Hva vil dere vite? | Prøv i Python |
| --- | --- |
| Hvor mye lys treffer sensoren? | `print(robot.ambient(3))` |
| Hvor mye lys reflekterer arket? | `print(robot.reflection(3))` |
| Hvilket fargenummer har brikken? | `print(robot.color(3))` |
| Er bryteren foran på ferja trykket inn? | `print(robot.pressed(1))` |
| Hvor langt er det til veggen i mm? | `print(robot.distance(4, "mm"))` |
| Hva viser motortelleren i grader? | `print(robot.degrees("C"))` |

## Fra robot til prosjekt

I Brick Studio styrer dere roboten. I kodevinduene på prosjektsidene regner dere på målingene.

Da en simulert lysfølger passerte 10°, målte den 68 % på vei ut og 66 % på vei tilbake. Klikk i koden her og trykk **Shift + Enter**.

```{.pyodide-python}
lys = [68, 66]
forskjell = abs(lys[1] - lys[0])
print(forskjell, "prosentpoeng")
```

Nå er `lys` en **liste**. Første tall er `lys[0]`, andre er `lys[1]`. Med `abs` får vi størrelsen på forskjellen, her to prosentpoeng. Ved −10° målte sensoren 46 % og 47 %. Bytt ut tallene og kjør igjen. Hvor var forskjellen minst?

[Prøv hele sveipet](lysfolger.md#python-1) · [Ta opp egne målinger](lysfolger.md#opptak) · [Tilbake til prosjektene](index.md)
