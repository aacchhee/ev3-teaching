# Fra lovlige steg til to søketrær

[Sorteringskarusell](sorteringskarusell.md) · [Ferje](ferje.md) · [Prosjektvalg](valg.md)

Ta fram tabellen med tilstander og handlinger. Bruk én node per tillatt tilstand og én pil per lovlig steg. Skriv en ordnet naboliste for hver node. Bruk samme rekkefølge i begge søk. **Gjør søkene for hånd.** Python skal ikke lete etter veien for dere.

## Hvem oppdager C først?

| Bredde-først-søk (BFS) | Dybde-først-søk (DFS) |
| --- | --- |
| Merk starten på nivå 0 og sett den i kø. | Merk starten og legg den øverst på en stabel. |
| Ta ut den fremste. Merk alle nye naboer i rekkefølge og legg dem bakerst. Tegn en kant til hver av dem. | Gå til første umerkede nabo. Tegn kanten, merk naboen og legg den øverst. Fortsett straks derfra. |
| Fortsett til køen er tom. Skriv nivå på hver ny node, én mer enn hos forelderen. | Hvis det ikke finnes en ny nabo, ta av øverste node og prøv videre fra den forrige. Fortsett til stabelen er tom. |

Prøv på pilene A→B, A→C, B→C og C→D i alfabetisk rekkefølge. I BFS ligger B og C i kø etter A. Dermed har C allerede forelder A når B behandles. I DFS går dere fra A til B og videre til C før dere går tilbake. Hvem er da forelder til C?

## Hvordan finner dere ruta i treet?

Tegn bare kanten som **først** oppdager en node i hvert tre. Følg foreldrene bakover fra mål og snu lista. Sammenlign lengdene. Hvorfor viser nivåene i BFS at ingen kortere vei finnes når alle steg teller likt? Hvis målet mangler, vis at alle piler ut fra besøkte noder ender i den samme besøkte mengden.

Sammenlign bare den valgte **ruta** med bevegelsene. Å gå tilbake i DFS er arbeid på papiret og trenger ikke være en lovlig bevegelse på maskinen.
