"""Bygg frittstående Jupyter-notatbøker fra de samme filene som kodevinduene."""
import ast
import json
from pathlib import Path
import re

ROT = Path(__file__).resolve().parents[1]
KODE = ROT / "kode"
UT = ROT / "notatboker"
BIBLIOTEK = json.loads((ROT / "nett/bibliotek.json").read_text(encoding="utf-8"))
NETT = "https://aacchhee.github.io/ev3-teaching"


TIPS = {
    "merker_og_smuss": 'Bytt `"."` med `"--"` på linjen med «Med smuss» for å tegne en stiplet linje.',
    "robotens_fart": 'Bytt `"."` med `"--"` på linjen med «Rå avstand» for å tegne en stiplet linje.',
    "transportband": 'Bytt `".-"` med `".--"` på linjen med «Sensor 3» for å få en stiplet linje.',
    "bilderekonstruksjon": 'Prøv en annen farge enn `"skyblue"` i `set_bad` for å markere de ukjente rutene.',
    "ferje": 'Bytt `"teal"` med `"orange"` i `barh` for å endre fargen i rutetabellen for uke 13.',
    "sorteringskarusell": 'Se hvordan `vis_karusell` finner neste plass ved et fast hopp i uke 13.',
}


def kilde(fil, moduler):
    # I notatboka ligger funksjonene i egne celler i stedet for lokale Python-moduler.
    s = (KODE / f"{fil}.py").read_text(encoding="utf-8")
    linjer = s.splitlines(keepends=True)
    for node in ast.parse(s).body:
        if isinstance(node, ast.ImportFrom) and node.module in moduler:
            linjer[node.lineno - 1:node.end_lineno] = [""] * (node.end_lineno - node.lineno + 1)
    return "".join(linjer).strip()


def bygg(navn, moduler):
    celler = []

    def legg(tekst, kode=False, skjul=False):
        celle = dict(cell_type="code" if kode else "markdown", metadata={},
                     id=f"del-{len(celler)}", source=tekst.strip().splitlines(keepends=True))
        if kode:
            celle.update(outputs=[], execution_count=None)
        if skjul:
            celle["metadata"]["jupyter"] = {"source_hidden": True}
        celler.append(celle)

    side = (ROT / "nett" / f"{navn}.qmd").read_text(encoding="utf-8")
    tittel = (ROT / f"{navn}.md").read_text(encoding="utf-8").splitlines()[0]
    programmer = [navn, *re.findall(r'program="(\w+)"', side)]
    tips = TIPS.get(navn, 'Bytt `"o-"` med `"o--"` i `plot` for å få en stiplet linje mellom punktene.')
    legg(f"""{tittel}

[Oppgave og ukeplan]({NETT}/{navn}.html) · [Python og egne målinger]({NETT}/data.html)

Velg **Kjør alle** første gang. Gå deretter til [Forsøket](#forsok) og endre én ting om gangen.
Eksempeldataene følger med. Du trenger Python 3, NumPy og Matplotlib.

Vil du endre hvordan resultatet vises? Se [prosjektfunksjonene](#funksjoner).
{tips}
Kjør cellen med funksjonen på nytt og så forsøket en gang til.

## Eksempeldata

Cellen lager en midlertidig mappe med prosjektets CSV-filer. Dine egne filer kan ligge ved siden av notatboka.""")
    data = ["from pathlib import Path", "from tempfile import TemporaryDirectory",
            "_eksempler = TemporaryDirectory()", 'MAPPE = Path(_eksempler.name) / ".prosjekt"',
            '(MAPPE / "raadata").mkdir(parents=True)']
    for mappe in (KODE, KODE / "raadata"):
        for fil in sorted(mappe.glob(f"sim_{navn}*.csv")):
            sti = fil.relative_to(KODE).as_posix()
            innhold = fil.read_text(encoding="utf-8")
            data.append(f'(MAPPE / "{sti}").write_text({innhold!r}, encoding="utf-8")')
    data.append('print("Eksempeldataene er klare.")')
    legg("\n".join(data), kode=True, skjul=True)
    legg("## Lese og behandle målinger\n\nHer finner du funksjonene som leser målefilene og sjekker verdiene.")
    for modul in moduler:
        if modul == moduler[-1]:
            legg('<a id="funksjoner"></a>\n\n## Prosjektfunksjoner')
        s = kilde(modul, moduler)
        legg(f"### {modul}.py\n\n{ast.get_docstring(ast.parse(s))}")
        legg(s, kode=True)
    legg(f"""<a id="forsok"></a>

## Forsøket

Start med `kilde = "sim"` for å bruke ferdige tabeller.
Med [CTMs måleleser]({NETT}/data.html#python-p%C3%A5-egen-maskin) installert kan du også bruke
`"raa"` for simulerte opptak eller `"egen"` for egne målinger.
Se [eksemplet i nettleseren]({NETT}/nett/{navn}.html) for valg av filer og innstillinger.""")
    start = side.split("## Uke 1")[0].split("\n\n")[2].split("<details>")[0].strip()
    if len(programmer) == 1:
        legg(start.replace("Klikk i koden og trykk **Shift + Enter**.", "Kjør cellen under."))
    for i, program in enumerate(programmer):
        if len(programmer) > 1:
            legg(["### Uke 1 · Finn høyden i én rute", "### Uke 2 · Velg sti",
                  "### Uke 3 · Sjekk anslaget etter at du har skrevet det ned"][i])
            legg(["Sammenlign rute (2,2) med (3,2). Bytt så `nivaaer` fra 9 til 5. Endret høydene seg?",
                  "Finn stigningen fra naboene. Fjern så `# ` foran `vis_stier(kart)` og kjør igjen.",
                  "Anslå høyden i (3,7) fra naboene rundt (2,6). Sett så `kontroll = True`."][i])
        s = kilde(program, moduler).replace('kilde = "raa"', 'kilde = "sim"')
        legg(s, kode=True)
    legg(f"[Andrey Chesnokov · Opphav og lisens]({NETT}/index.html#lisens)")
    bok = dict(nbformat=4, nbformat_minor=5, cells=celler,
               metadata=dict(kernelspec=dict(display_name="Python 3", language="python", name="python3")))
    (UT / f"{navn}.ipynb").write_text(json.dumps(bok, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    UT.mkdir(exist_ok=True)
    for navn, moduler in BIBLIOTEK.items():
        bygg(navn, moduler)
