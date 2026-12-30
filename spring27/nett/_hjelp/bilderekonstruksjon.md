<details>
<summary>Slik bruker dere egne målinger</summary>

Velg **Filer → Åpne filer** i kodevinduet for uka. Bruk navnene fra fillista. Sett `kilde = "egen"`. I linjen med funksjonskallet legger dere til argumentene for uka rett før den siste parentesen. Bytt ut eksemplene med deres egne målinger.

Legg til `, filer={"ark1": "forste.csv", "ark2": "andre.csv"}, null=(25, 80), trinn=(32, -21)`.

Skriv motor B først og motor C sist i begge parene. Bruk avlesningene i første rute som `null` og endringen per kolonne og rad som `trinn`. Ta med fortegnene.

Lagre koden før dere forlater siden. Ved ny innlasting må dere velge filene på nytt.

</details>

<details>
<summary>Se funksjonene og endre dem selv</summary>

[Last ned Jupyter-notatbok (.ipynb)](/notatboker/bilderekonstruksjon.ipynb){download="bilderekonstruksjon.ipynb"}. Den inneholder startkoden, eksempeldataene og funksjonene som brukes her. Velg **Kjør alle** og gå til «Forsøket».

Åpne en Python-fil for å se koden direkte.

- [piksler.py](/kode/piksler.py) · Bilderekonstruksjon · Et utsnitt i hver av to skanninger. Rad før kolonne.
- [stopp.py](/kode/stopp.py) · Velg én avlesning per stabilt stopp.
- [opptak.py](/kode/opptak.py) · Felles inngang for opptak. Prosjekttabeller leses fortsatt av les.py.
- [les.py](/kode/les.py) · Les prosjektfiler ved siden av startprogrammet. Virker også i Matematikkverksted.

</details>
