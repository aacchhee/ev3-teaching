<details>
<summary>Slik bruker dere egne målinger</summary>

Velg **Filer → Åpne filer** i kodevinduet for uka. Åpne begge originalfilene. Sett `kilde = "egen"` og skriv disse linjene rett før `resultat = vis_bilde(...)`. Bytt ut filnavn og tall med deres egne.

~~~python
filer = {"ark1": "forste.csv", "ark2": "andre.csv"}
null = {"ark1": (24, 512), "ark2": (27, 1535)}
trinn = (102.3, 102.3)
~~~

Skriv motor B først og C sist. Hent `null` fra første stabile stopp i (0,0) i hver fil og `trinn` fra endringen per rute. Hvis trinnene varierer mellom skanningene, kan dere skrive dem som to par på samme måte som `null`.

Legg til `, filer=filer, null=null, trinn=trinn` før siste parentes i linjen med `vis_bilde`. Sammenlign med den ferdige linjen for uke 4.

~~~python
resultat = vis_bilde(kilde, forsok, venstre, filer=filer, null=null, trinn=trinn)
~~~

I uke 5 og 6 beholder dere også argumentene som står i koden for uka. Bytt mellom `forsok = "ark1"` og `forsok = "ark2"` og sjekk filnavnet i utskriften. Hent kontrollpunktene fra samme skanning som randen.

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
