# Samme naboregel for to måleserier

[B1a · Merker og smuss](B1a.md) · [B1b · Robotens fart](B1b.md) · [Felles kode](kode/varme.py)

Bruk «Gitter», «Eulers metode», «Stabilitet» og «Varmeligningen som filter» i PDE. Dere kan starte her før dere har lest alle kapitlene.

1. Tegn tre nabopunkter. Avstanden $h$ mellom dem må være lik. I B1a er aksen sted i mm. I B1b er den kjøretid i sekunder. Sjekk rekkefølge og hull. Funksjonen `jevnt` bruker rette linjer mellom målinger. Mellom 10 ved 0 s og 16 ved 0,3 s blir anslaget ved 0,2 s lik 14. Nye punkter gir ingen ny informasjon.
2. La måleserien være startverdiene i $u_τ=κu_{xx}$. Her står $x$ for aksen dere nettopp valgte. **Kunstig diffusjonstid** $τ$ er uten enhet og styrer glattingen. Klokka på bilen går uavhengig av den. Med $κ$ i kvadratet av aksens enhet og $r=κΔτ/h^2$ får vi

$$
M_{ny}=M+r(V-2M+H),\qquad 0\le r\le 1/2.
$$

Bruk venstre nabo $V$, midten $M$ og høyre nabo $H$ fra **forrige** steg. Kopier endeverdiene uendret. For 8, 20 og 12 med $r=0{,}25$ får vi $20+0{,}25(8-40+12)=15$. Dekk til linjen med `ny[i]` i malen, skriv den selv og sjekk tallet.

3. Prøv to steg på 0, 4, 0, 4, 0 for hånd ved $r=1/2$ og $0{,}6$. Når får midten negativ vekt? Programmet avviser ustabile valg. Se bort fra ytterkantene når dere sammenligner signaler.
4. **Tidsstegfeil** · Sammenlign `glatt(y, r, steg)` og `glatt(y, r/2, 2*steg)` for den samme serien $y$. Total diffusjonstid er lik. Bruk største absolutte forskjell som mål på virkningen av tidssteget.
5. **Hvor mye glatter vi?** · Behold $h$, $κ$ og $Δτ$ og øk bare antall steg. Da endres diffusjonstiden. Lagre en figur som viser hvilken detalj som forsvinner først.
