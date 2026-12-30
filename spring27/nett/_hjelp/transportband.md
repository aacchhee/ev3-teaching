<details>
<summary>Slik bruker dere egne målinger</summary>

Velg **Filer → Åpne filer** i kodevinduet for uka. Bruk navnene fra fillista. Sett `kilde = "egen"`. I linjen med funksjonskallet legger dere til argumentene for uka rett før den siste parentesen. Bytt ut eksemplene med deres egne målinger.

Legg til `, filer={"A": "rolig.csv", "B": "rask.csv"}, avstand_mm=72, kalibrering=((7, 80), (9, 74)), vindu=(0, 2.875, 4.7)`.

Oppgi svart og hvitt for sensor 3, så for sensor 4. I `vindu` skriver dere felles starttid, sluttid for sensor 3 og sluttid for sensor 4 i sekunder. Velg tidene på nytt når dere bytter opptak.

Lagre koden før dere forlater siden. Ved ny innlasting må dere velge filene på nytt.

</details>

<details>
<summary>Se funksjonene og endre dem selv</summary>

[Last ned Jupyter-notatbok (.ipynb)](/notatboker/transportband.ipynb){download="transportband.ipynb"}. Den inneholder startkoden, eksempeldataene og funksjonene som brukes her. Velg **Kjør alle** og gå til «Forsøket».

Åpne en Python-fil for å se koden direkte.

- [papirbane.py](/kode/papirbane.py) · Transportbånd · Lag to anslag fra første sensor. Velg forsøk A eller B.
- [opptak.py](/kode/opptak.py) · Felles inngang for opptak. Prosjekttabeller leses fortsatt av les.py.
- [les.py](/kode/les.py) · Les prosjektfiler ved siden av startprogrammet. Virker også i Matematikkverksted.

</details>
