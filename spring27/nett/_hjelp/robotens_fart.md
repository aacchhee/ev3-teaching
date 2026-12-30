<details>
<summary>Slik bruker dere egne målinger</summary>

Velg **Filer → Åpne filer** i kodevinduet for uka. Bruk navnene fra fillista. Sett `kilde = "egen"`. I linjen med funksjonskallet legger dere til argumentene for uka rett før den siste parentesen. Bytt ut eksemplene med deres egne målinger.

Legg til `, tur1="tur.csv", omkrets_mm=176`. I **uke 6** legger dere også til `, tur2="ny_tur.csv"`.

Hvis begge tellerne øker når bilen rygger, legg til `, fortegn=(1, 1)`. Bruk `, periode_ms=50` for en måleperiode på 50 ms. Med `, del_s=(0.1, 3.8)` velger dere en sammenhengende del av opptaket i sekunder.

Lagre koden før dere forlater siden. Ved ny innlasting må dere velge filene på nytt.

</details>

<details>
<summary>Se funksjonene og endre dem selv</summary>

[Last ned Jupyter-notatbok (.ipynb)](/notatboker/robotens_fart.ipynb){download="robotens_fart.ipynb"}. Den inneholder startkoden, eksempeldataene og funksjonene som brukes her. Velg **Kjør alle** og gå til «Forsøket».

Åpne en Python-fil for å se koden direkte.

- [fartsmaling.py](/kode/fartsmaling.py) · Robotens fart · Sammenlign endringene mellom de samme tidspunktene.
- [varme.py](/kode/varme.py) · Felles mal for merker og fart. Velg et sammenhengende måleintervall.
- [opptak.py](/kode/opptak.py) · Felles inngang for opptak. Prosjekttabeller leses fortsatt av les.py.
- [les.py](/kode/les.py) · Les prosjektfiler ved siden av startprogrammet. Virker også i Matematikkverksted.

</details>
