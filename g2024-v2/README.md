# Versjon 2 · Robotprosjekter i IMAG2024

Fem prosjekter på to uker hver, etter to uker med oppstart. I hvert prosjekt **måler** roboten noe, dere **regner** på målingene, og til slutt **gjør roboten** noe dere har regnet ut.

| Uke | Kapittel | Matematikk |
|:--|:--|:--|
| 1–2 | [1 Bygg en robot som kan måle](ingmat2/modules/robot/g2024v2/robot-01-start.qmd) | funksjoner av to variable, nivåkurver |
| 3–4 | [2 Landskapet av lys](ingmat2/modules/robot/g2024v2/robot-02-landscape.qmd) | gradient, ekstremalpunkter, Taylor |
| 5–6 | [3 Køen som går bakover](ingmat2/modules/robot/g2024v2/robot-03-ring.qmd), hele klassen | Eulers metode, stabilitet, bevaringslov |
| 7 | Presentasjoner: kapittel 2 eller 3 | |
| 8–9 | [4 Felt på gulvet](ingmat2/modules/robot/g2024v2/robot-04-fields.qmd) | Laplaces ligning eller varmeligningen |
| 10–11 | [5 Støvsugeren med sju regler](ingmat2/modules/robot/g2024v2/robot-05-vacuum.qmd) | logikk, kvantorer, mengder |
| 12–13 | [6 Finn fram i leiligheten](ingmat2/modules/robot/g2024v2/robot-06-apartment.qmd) | kongruens, grafer, induksjon |
| 14 | Presentasjoner: kapittel 4, 5 eller 6 | |

Kapittel 7–9 har korte forsøk som kan utvide eller erstatte et prosjekt: [kurver](ingmat2/modules/robot/g2024v2/robot-07-curves.qmd), [differensligninger](ingmat2/modules/robot/g2024v2/robot-08-models.qmd) og [grafer og hele tall](ingmat2/modules/robot/g2024v2/robot-09-graphs.qmd).

## Innhold

- `ingmat2/`: én Quarto-fil per prosjekt, med samme mappestruktur som INGMAT2
- [`kode/`](kode): robotkommandoer, simulator, startprogrammer og simulerte reservedata
- [`utskrift/`](utskrift): dørlapper og gråtoneark

## Prøv koden

Startprogrammene trenger bare Python. Uten kloss bruker de simulatoren.

```sh
cd kode
python u1_test.py
```

På klossen brukes [EV3 MicroPython 2.0](https://pybricks.com/ev3-micropython/). Koden er prøvd i simulatoren, men ikke ennå på en fysisk robot.

## Ta kapitlene inn i INGMAT2

Kopier innholdet i `ingmat2/` til roten av [ingmat2_ntnu](https://github.com/aacchhee/ingmat2_ntnu), og legg `robot/g2024v2` til i `courses/imag2024.yml`. Et emne kan bare bruke én robotmodul om gangen. Bygg med `python scripts/build_courses.py imag2024`.
