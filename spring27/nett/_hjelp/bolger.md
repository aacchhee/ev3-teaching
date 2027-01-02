<details>
<summary>Slik bruker dere egne målinger</summary>

Sett `kilde = "egen"`. Les av filmen bilde for bilde og skriv målingene i kodevinduet. Videoene blir på kameraet eller maskinen deres. I linjen med funksjonskallet legger dere til argumentene for uka rett før den siste parentesen. Bytt ut eksemplene med deres egne målinger.

- **Uke 7 og 8** bruker `, bilder_s=120, skala=1000, lengde_m=2.4, utreise=[(19, 450, 8), (31, 1050, 8)]`. Hver rad gir bildenummer, sted og utslag i piksler. Målestokken er i piksler per meter.
- **Uke 8** trenger også returen etter at dere har skrevet ned anslaget. Sett `kontroll = True` og legg til for eksempel `, retur=[(85, 1050, -7), (97, 450, -6)]`. Bruk samme sted for merke B begge veier.
- **Uke 9** bruker `, knuter_px=[1200, 2400], knuteskala=1000, telling=(36, 498, 120, 10)`. Oppgi første og siste bilde, bilder per sekund og antall veivrunder. Med håndhjul er dette alt dere trenger.

Har dere et eldre motorisert opptak med tilhørende CSV-fil? Velg **Filer → Åpne filer**. Sjekk at start og slutt stemmer i begge opptakene. For en telling på to sekunder, for eksempel `telling=(36, 276, 120, 8)`, kan tillegget være `, motorfil="motor.csv", motortider=(0, 2), veiv_per_runde=3, bekreftet=True`.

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
