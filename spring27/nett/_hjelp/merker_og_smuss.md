<details>
<summary>Slik bruker dere egne målinger</summary>

Velg **Filer → Åpne filer** i kodevinduet for uka. Bruk navnene fra fillista. Sett `kilde = "egen"`. I linjen med funksjonskallet legger dere til argumentene for uka rett før den siste parentesen. Bytt ut eksemplene med deres egne målinger.

Legg til `, ark=[(("ren.csv", 0), ("smuss.csv", 0))], omkrets_mm=180`. Tallet etter hvert filnavn er avstanden i mm til nullmerket.

I **uke 6** legger dere til et nytt par i samme liste. Skriv for eksempel dette over funksjonskallet og legg til `, ark=ark, omkrets_mm=180` i kallet.

~~~python
ark = [(("ren.csv", 0), ("smuss.csv", 0)),
       (("ny_ren.csv", 0), ("ny_smuss.csv", 0))]
~~~

Lagre koden før dere forlater siden. Ved ny innlasting må dere velge filene på nytt.

</details>

<details>
<summary>Se funksjonene og endre dem selv</summary>

[Last ned Jupyter-notatbok (.ipynb)](/notatboker/merker_og_smuss.ipynb){download="merker_og_smuss.ipynb"}. Den inneholder startkoden, eksempeldataene og funksjonene som brukes her. Velg **Kjør alle** og gå til «Forsøket».

Åpne en Python-fil for å se koden direkte.

- [striper.py](/kode/striper.py) · Merker og smuss · Et treff er en hel rekke punkter under terskelen.
- [varme.py](/kode/varme.py) · Felles mal for merker og fart. Velg et sammenhengende måleintervall.
- [kjore.py](/kode/kjore.py) · Fra turer med kjørebasen til målinger på gulv og papir.
- [opptak.py](/kode/opptak.py) · Felles inngang for opptak. Prosjekttabeller leses fortsatt av les.py.
- [les.py](/kode/les.py) · Les prosjektfiler ved siden av startprogrammet. Virker også i Matematikkverksted.

</details>
