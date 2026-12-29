Prøv én funksjon i nettleseren. Bruk `return` og trykk **Sjekk**. Kodevinduene er uavhengige. Ta funksjonen med til egen fil i VS Code.

### Hvem får verdien på grensen?

Et kort er mørkt når $R<t$, ellers lyst. Prøv mørke 12 og 18, lyse 21 og 29. Hvilke heltall $t$ fra 0 til 100 virker? Tegn et Venn-diagram med en annen høyde som tillater 21, 22 og 23.

Returner `True` hvis `mork` er strengt under `t` og `lys` er minst `t`.

```{.py-exercise}
#| label: ev3-threshold-first
#| caption: Kan vi selge én innstilling til alle?
#| task: "Fullfør godkjent(mork, lys, t). mork er største mørke verdi og lys er minste lyse. Returner True når alle mørke er strengt under t og alle lyse minst t."
def godkjent(mork, lys, t):
    pass

## TESTS ##
check(godkjent(18, 21, 21), True)
check(godkjent(18, 21, 18), False)
check(godkjent(21, 21, 21), False)
```

### Prøv tre høyder

Endre siste mørke 21 til 20. Hva skjer med mulige terskler?

```{.pyodide-python}
#| label: ev3-threshold-investigate
#| feedback-policy: python-debugging
#| task: "Finn mengder av terskler. Bruk snitt, union og kvantorer til å prøve en garanti for en kortleser."
kort = [([12, 18], [21, 29]), ([16, 20], [23, 28]), ([19, 21], [25, 31])]
for mork, lys in kort:
    print(max(mork), min(lys))
```

### Egne kort i VS Code

1. Lag mengden $T(h)$ av alle terskler som virker i høyde $h$. Start med `set()` og bruk `.add(t)`. Finn snitt og union med `&` og `|`.
2. Lag tre eksempler. I det første er én høyde umulig. I det andre fungerer høydene bare hver for seg. I det tredje passer én terskel for alle. Prøv også verste målefeil på ±2 prosentpoeng innenfor 0–100.
3. La $G(h,t)$ bety at alle kort ved høyde $h$ leses riktig. Bevis én implikasjon og finn moteksempel til den omvendte.

$$\forall h\,\exists t\,G(h,t) \qquad\qquad \exists t\,\forall h\,G(h,t)$$

[Gå videre til ny prøve](#threshold-research)
