# Fra fire naboer til et anslag

[Prosjektvalg](valg.md) · [Fjellkartlegging](fjellkartlegging.md) · [Lysfølger](lysfolger.md) · [Kjørelengde](kjorelengde.md)

Dette er en snarvei til «Gradient og stivalg» og «Tangentplan og målinger» i Felles. Bruk den selv om dere ikke har kommet til Taylors teorem.

## Hvor raskt endrer temperaturen seg?

En plate har temperatur 20 °C i midten. Én cm til venstre og høyre er det 18 og 24 °C. Én cm ned og opp er det 21 og 19 °C. Vi sammenligner punkter på hver side og deler på **hele** avstanden mellom dem.

$$
g_x\approx(24-18)/2=3,\quad g_y\approx(19-21)/2=-1.
$$

Gradienten er omtrent $(3,-1)$ i °C/cm. Går vi i retning $(3,4)$, er lengden av retningsvektoren 5. Per cm langs denne retningen er stigningen omtrent $3\cdot3/5-1\cdot4/5=1$ °C/cm. En slik retningsderivert krever samme lengdeenhet på begge aksene.

## Hva vil termometeret vise litt lenger bort?

Tangentplanet gir $f(x+h,y+k)\approx f(x,y)+g_x h+g_y k$. Et lite steg 0,2 cm til høyre og 0,1 cm opp gir anslaget $20+3\cdot0{,}2-0{,}1=20{,}5$ °C.

Her bruker vi de faktiske stegene. Dette virker også for ulike enheter på aksene når hvert produkt får riktig enhet.

Måler vi 20,3 °C, er avviket målt minus anslått lik −0,2 °C. Hvor stor er forskjellen sammenlignet med to målinger på samme sted?
