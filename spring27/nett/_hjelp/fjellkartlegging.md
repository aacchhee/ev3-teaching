<details>
<summary>Slik leser dere en CSV-fil fra skanneren</summary>

Velg **Filer → Åpne filer** i kodevinduet for uka. Sett `kilde = "egen"` og bytt ut linjen som begynner med `kart =` med eksemplet under. Bruk navnet som står i fillista og deres egne mål fra [skanneren](/utstyr/skanner.md).

~~~python
kart = les_kart(kilde, fil="kart.csv", null=(24, 512),
                trinn=(102.3, 102.3), graatrapp=[6, 24, 43, 61, 80])
~~~

- Skriv B først og C sist. Hent `null` fra første stabile stopp i (0,0) med `v_ready = 1`. Bruk endringen per rute med fortegn som `trinn`. En endring på +1023° over ti ruter gir 102,3° per rute.
- Skriv de fem lysverdiene i `graatrapp` fra 0 til 400 m.
- I uke 3 setter dere inn `, kontroll=kontroll` før siste parentes. Da kan dere fortsatt velge når dere vil åpne kontrollmålingene.

Sjekk at filnavnet stemmer i utskriften. Lagre koden før dere forlater siden. Ved ny innlasting må dere velge fila på nytt.

</details>

<details>
<summary>Se funksjonene og endre dem selv</summary>

[Last ned Jupyter-notatbok (.ipynb)](/notatboker/fjellkartlegging.ipynb){download="fjellkartlegging.ipynb"}. Den inneholder startkoden, eksempeldataene og funksjonene som brukes her. Velg **Kjør alle** og gå til «Forsøket».

Åpne en Python-fil for å se koden direkte.

- [terreng.py](/kode/terreng.py) · Innlesing, kart og tabeller til Fjellkartlegging.
- [stopp.py](/kode/stopp.py) · Velg én avlesning per stabilt stopp.
- [opptak.py](/kode/opptak.py) · Felles inngang for opptak. Prosjekttabeller leses fortsatt av les.py.
- [les.py](/kode/les.py) · Les prosjektfiler ved siden av startprogrammet. Virker også i Matematikkverksted.

</details>
