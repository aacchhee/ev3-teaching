<details>
<summary>Slik bruker dere egne målinger</summary>

Velg **Filer → Åpne filer** i kodevinduet for uka. Bruk navnene fra fillista. Sett `kilde = "egen"`. I kallet til `vis_logg` eller `vis_rutetabell` legger dere til argumentene for uka rett før den siste parentesen. Bytt ut eksemplene med deres egne målinger.

Skriv `farger` med egne målte koder over funksjonskallet. I uke 10 og 11 skriver dere også en liste med filnavn og hendelser. Bruk ett eget opptak per prøve. Eksemplet viser to opptak fra `D3.py` der hendelsene allerede ligger i filene.

~~~python
proever = [("prøve 1.csv", []), ("prøve 2.csv", [])]
~~~

Med egne notater erstatter dere hver tomme liste med hendelsene for den prøven. I uke 11 kaller dere lista med de nye opptakene `kontrollproever`. Sett `kontroll = True` etter forutsigelsen. Selve funksjonskallet skal fortsatt stå innrykket under `if kontroll:`.

- **Uke 10** bruker `, farger=farger, proever=proever`.
- **Uke 11** bruker `, farger=farger, kontrollproever=kontrollproever`.
- **Uke 13** bruker `, farger=farger, tomtur="tomtur.csv", rundturer=6`.

Uke 12 og 14 bruker bare kodene dere skriver inn.

Lagre koden før dere forlater siden. Ved ny innlasting må dere velge filene på nytt.

</details>

<details>
<summary>Se funksjonene og endre dem selv</summary>

[Last ned Jupyter-notatbok (.ipynb)](/notatboker/ferje.ipynb){download="ferje.ipynb"}. Den inneholder startkoden, eksempeldataene og funksjonene som brukes her. Velg **Kjør alle** og gå til «Forsøket».

Åpne en Python-fil for å se koden direkte.

- [overfart.py](/kode/overfart.py) · Ferje · Papirprøver og rutetider. Ingen styring eller søkealgoritme.
- [diskret.py](/kode/diskret.py) · Les observasjoner. Ingen styring av utstyr.
- [stopp.py](/kode/stopp.py) · Velg én avlesning per stabilt stopp.
- [opptak.py](/kode/opptak.py) · Felles inngang for opptak. Prosjekttabeller leses fortsatt av les.py.
- [les.py](/kode/les.py) · Les prosjektfiler ved siden av startprogrammet. Virker også i Matematikkverksted.

</details>
