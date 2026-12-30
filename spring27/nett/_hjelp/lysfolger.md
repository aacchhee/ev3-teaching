<details>
<summary>Slik bruker dere egne målinger</summary>

Velg **Filer → Åpne filer** i kodevinduet for uka. Bruk navnene fra fillista. Sett `kilde = "egen"`. I linjen med funksjonskallet legger dere til argumentene for uka rett før den siste parentesen. Bytt ut eksemplene med deres egne målinger.

- **Uke 1** bruker `, filer={"sveip1": "ut.csv", "sveip2": "tilbake.csv"}`.
- **Uke 2** bruker `, filer={"nett": "nett.csv"}`.
- **Uke 3** bruker `, filer={"nett": "nett.csv", "steg": "steg.csv"}, maal=[(0, 0), (5, 0)]`.

Legg også til `, null=(30, 80), forhold=(3, -5)` hvis dere har samme nullpunkt i alle filene. Med nullbryter bruker dere i stedet ordboka `null` i oppgaven og legger til `, null=null`.

Lagre koden før dere forlater siden. Ved ny innlasting må dere velge filene på nytt.

</details>

<details>
<summary>Se funksjonene og endre dem selv</summary>

[Last ned Jupyter-notatbok (.ipynb)](/notatboker/lysfolger.ipynb){download="lysfolger.ipynb"}. Den inneholder startkoden, eksempeldataene og funksjonene som brukes her. Velg **Kjør alle** og gå til «Forsøket».

Åpne en Python-fil for å se koden direkte.

- [lysmaling.py](/kode/lysmaling.py) · Lysfølger · Sveip og lysflate. Alle vinkler er sensorvinkler.
- [stopp.py](/kode/stopp.py) · Velg én avlesning per stabilt stopp.
- [opptak.py](/kode/opptak.py) · Felles inngang for opptak. Prosjekttabeller leses fortsatt av les.py.
- [les.py](/kode/les.py) · Les prosjektfiler ved siden av startprogrammet. Virker også i Matematikkverksted.

</details>
