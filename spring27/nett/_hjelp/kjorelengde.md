<details>
<summary>Slik bruker dere egne målinger</summary>

Velg **Filer → Åpne filer** i kodevinduet for uka. Bruk navnene fra fillista. Sett `kilde = "egen"`. I linjen med funksjonskallet legger dere til argumentene for uka rett før den siste parentesen. Bytt ut eksemplene med deres egne målinger.

I uke 1 kan dere begynne med én tur. Da blir siste linje for eksempel

~~~python
resultat = vis_turer(kilde, hjulavstand, turer=[("tur1.csv", 25, 0.9, 290)], omkrets_mm=176)
~~~

Hver tur har filnavn, pådrag i prosent, tid i sekunder og målebånd i mm. For en lengre liste kan dere skrive `turer = [...]` over kallet og legge til `, turer=turer, omkrets_mm=176` i kallet.

- **Uke 2 og 3** trenger alle ni kombinasjonene og minst tre turer i midten.
- **Uke 3** trenger også `, nye_turer=nye_turer` ved kontroll. Lag lista med de to nye turene på samme måte.

Lagre koden før dere forlater siden. Ved ny innlasting må dere velge filene på nytt.

</details>

<details>
<summary>Se funksjonene og endre dem selv</summary>

[Last ned Jupyter-notatbok (.ipynb)](/notatboker/kjorelengde.ipynb){download="kjorelengde.ipynb"}. Den inneholder startkoden, eksempeldataene og funksjonene som brukes her. Velg **Kjør alle** og gå til «Forsøket».

Åpne en Python-fil for å se koden direkte.

- [bilturer.py](/kode/bilturer.py) · Kjørelengde · Hver rad beskriver én avsluttet tur.
- [kjore.py](/kode/kjore.py) · Fra turer med kjørebasen til målinger på gulv og papir.
- [opptak.py](/kode/opptak.py) · Felles inngang for opptak. Prosjekttabeller leses fortsatt av les.py.
- [les.py](/kode/les.py) · Les prosjektfiler ved siden av startprogrammet. Virker også i Matematikkverksted.

</details>
