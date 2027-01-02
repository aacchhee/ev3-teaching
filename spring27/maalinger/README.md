# Bygg nettstedet og prosjektpakkene

Hvert prosjekt har én side, for eksempel `kjorelengde.md`. Kodevinduene på siden og ZIP-fila til egen maskin lages av de samme filene.

| Mappe | Innhold |
| --- | --- |
| `uker/<prosjekt>` | Ett program per uke og `maalinger.py`, der studentene skriver inn egne mål |
| `robot` | Ett robotprogram per prosjekt. Kommentarene øverst sier hva Brick Studio skal registrere, hva opptakene heter og hvilken side de sendes til. |
| `verktoy` | Funksjonene som leser, regner og tegner, og de simulerte eksemplene |
| `nett` | `start.lua` lager kodevinduene, `opptak.js` viser opptakene fra Brick Studio, `pakker.py` lager ZIP-filene og `omdiriger.py` tar vare på gamle adresser |

Tekst som bare gjelder nettsiden, står i `::: {.nett}` eller `[…]{.nett}`. Tekst som bare gjelder notatboka i ZIP-fila, står i `{.maskin}`.

## Bygg

Dere trenger Quarto (prøvd med 1.11.10), NumPy og Matplotlib. Fra `spring27` henter dere de prøvde utgavene av CTM slik.

```sh
git clone https://github.com/Erasmus-CTM/pyodide-interaktiv.git ../../pyodide-interaktiv
git -C ../../pyodide-interaktiv switch --detach 7f028b1fa3c3a62332b2d957526ce2f6e6436640
git clone https://github.com/Erasmus-CTM/ctm-libs.git ../../ctm-libs
git -C ../../ctm-libs switch --detach 2330f5c63bcf9867701567a44ee05a9f33e2e702
mkdir -p _extensions
cp -R ../../ctm-libs/_extensions/ctm-libs ../../pyodide-interaktiv/_extensions/pyodide-interaktiv _extensions/
quarto render --profile ctm
python vis_nett.py
```

Åpne adressen i terminalen. Sending fra Brick Studio virker bare når begge ligger på samme nettsted, slik de gjør på GitHub Pages.

## Test

```sh
PYTHONPATH=_extensions/ctm-libs/python python -m unittest discover -s tester
python tester/sjekk_nett.py
```

Testene kjører ukeprogrammene med eksemplene og med kopier av opptakene som egne målinger. Ved sammenligning av simulerte opptak og ferdige tabeller i «Robotens fart» er toleransen 10⁻⁹ i de oppgitte enhetene.

[Simulert prøvetur](simulert-tur.csv) har et lengre tidssteg og én avstand på 2550 mm og brukes til feilsøking, også i [øvingssiden](ev3.qmd).
