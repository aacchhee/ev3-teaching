<details>
<summary>Slik bruker dere egne målinger</summary>

Velg **Filer → Åpne filer** i kodevinduet for uka. Bruk navnene fra fillista. Sett `kilde = "egen"`. I linjen med funksjonskallet legger dere til argumentene for uka rett før den siste parentesen. Bytt ut eksemplene med deres egne målinger.

- **Uke 10 og 11** bruker `, farger=farger, grader=-90, runder=runder`. Skriv `farger` og `runder` over funksjonskallet. I uke 10 holder det med første runde. I uke 11 åpner dere begge filene og fører opp begge rundene. Sett `kontroll = True` når dere er klare til å prøve regelen på den nye runden.
- **Uke 14** bruker `, farger=farger, grader=-90, rutefil="rute.csv", observerte=[0, 5, 7]`. Før opp plassene dere faktisk leste av.

~~~python
farger = {5: "rod", 2: "bla", 6: "tom"}
runder = [("runde1.csv", [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0]),
          ("runde2.csv", [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0])]
~~~

Eksemplene bruker `fortegn = -1` i `D1.py`. Hvis C øker med 90° fra 0 til 1, bruker dere `fortegn = 1` i `D1.py` og `grader=90` i alle tre kodevinduene. Fyll inn alle kjente farger. Kode 0 og koder som mangler i `farger`, vises som `ukjent`.

Uke 12 og 13 bruker bare tallene fra papirskiva.

Lagre koden før dere forlater siden. Ved ny innlasting må dere velge filene på nytt.

</details>

<details>
<summary>Se funksjonene og endre dem selv</summary>

[Last ned Jupyter-notatbok (.ipynb)](/notatboker/sorteringskarusell.ipynb){download="sorteringskarusell.ipynb"}. Den inneholder startkoden, eksempeldataene og funksjonene som brukes her. Velg **Kjør alle** og gå til «Forsøket».

Åpne en Python-fil for å se koden direkte.

- [karusell.py](/kode/karusell.py) · Sorteringskarusell · Papirforsøk. Feilregelen skal aldri styre en motor.
- [diskret.py](/kode/diskret.py) · Les observasjoner. Ingen styring av utstyr.
- [stopp.py](/kode/stopp.py) · Velg én avlesning per stabilt stopp.
- [opptak.py](/kode/opptak.py) · Felles inngang for opptak. Prosjekttabeller leses fortsatt av les.py.
- [les.py](/kode/les.py) · Les prosjektfiler ved siden av startprogrammet. Virker også i Matematikkverksted.

</details>
