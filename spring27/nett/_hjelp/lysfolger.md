<details>
<summary>Slik bruker dere egne målinger</summary>

Velg **Filer → Åpne filer** i kodevinduet for uka. Bruk navnene fra fillista. Sett `kilde = "egen"`. I linjen med funksjonskallet legger dere til argumentene for uka rett før den siste parentesen. Bytt ut eksemplene med deres egne målinger.

- **Uke 1** bruker `, filer={"sveip1": "ut.csv", "sveip2": "tilbake.csv"}`.
- **Uke 2** bruker `, filer={"nett": "nett.csv"}`.
- **Uke 3** bruker `, filer={"nett": "nett.csv", "steg": "steg.csv"}, maal=[(0, 0), (15, 0)]`. Bruk samme start og mål som i `A2.py`. Sett `kontroll = True` når anslaget er klart.

Med `A2.py` leser dere `C_deg` og `B_deg` ved 0 ms i hver fil. Trekk 195 fra C og behold B. Skriv nullparene i ordboka `null` over funksjonskallet og legg til `, null=null` i kallet hver uke. Eksemplet viser uke 3 med et eget nullpar for hver fil.

~~~python
null = {"nett": (-170, 78), "steg": (-161, 80)}
resultat = vis_lys(kilde, i, j, prove, kontroll,
                   filer={"nett": "nett.csv", "steg": "steg.csv"},
                   maal=[(0, 0), (15, 0)], null=null)
~~~

Har dere et annet oppsett uten nullbryter med samme vinkelrekker som simuleringen og ett felles nullpunkt, kan dere bruke `, null=(30, 80), forhold=(3, -5)`. Oppgi egne mål med fortegn i rekkefølgen C, B.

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
