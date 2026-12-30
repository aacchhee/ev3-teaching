<details>
<summary>Slik bruker dere egne målinger</summary>

Sett `kilde = "egen"`. I linjen med funksjonskallet legger dere til argumentene for uka rett før den siste parentesen. Bytt ut eksemplene med deres egne målinger.

- **Uke 7 og 8** bruker `, bilder_s=120, skala=1000, lengde_m=1.1, utreise=[(12, 200, 40), (36, 700, 38)]`. Hver rad gir bildenummer, sted og utslag i piksler.
- **Uke 8** trenger også returen ved kontroll, for eksempel `, retur=[(74, 700, -37), (98, 200, -36)]`.
- **Uke 9** bruker `, knuter_px=[346, 596, 849], knuteskala=1000, telling=(36, 276, 120, 8)`. Oppgi første og siste bilde, bilder per sekund og antall veivrunder.

Vil dere sammenligne med motoren? Velg **Filer → Åpne filer**. Når dere har sjekket at tidsrommene stemmer, legg til `, motorfil="motor.csv", motortider=(0, 2), veiv_per_runde=3, bekreftet=True`.

Lagre koden før dere forlater siden. Ved ny innlasting må dere velge filene på nytt.

</details>

<details>
<summary>Se funksjonene og endre dem selv</summary>

[Last ned Jupyter-notatbok (.ipynb)](/notatboker/bolger.ipynb){download="bolger.ipynb"}. Den inneholder startkoden, eksempeldataene og funksjonene som brukes her. Velg **Kjør alle** og gå til «Forsøket».

Åpne en Python-fil for å se koden direkte.

- [bolgemaling.py](/kode/bolgemaling.py) · Bølgepuls og stående bølger · Bildetelling. Bestem farten før dere viser modellen.
- [opptak.py](/kode/opptak.py) · Felles inngang for opptak. Prosjekttabeller leses fortsatt av les.py.
- [les.py](/kode/les.py) · Les prosjektfiler ved siden av startprogrammet. Virker også i Matematikkverksted.

</details>
