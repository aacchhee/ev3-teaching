"""Lag én ZIP per prosjekt med oppgaven som notatbok, ukeprogrammene og alt de bruker."""
import ast
import json
from pathlib import Path
import re
import zipfile

ROT = Path(__file__).resolve().parents[1]
UT = ROT / "pakker"
NETT = "https://aacchhee.github.io/ev3-teaching/"
LESER = ROT / "_extensions/ctm-libs/python/ctm_data.py"
BLOKK = re.compile(r'^::: \{#[\w-]+ \.ukekode prosjekt="(\w+)" program="(\w+)"\}\n:::\n', re.M)
SEDDEL = "from maalinger import maalinger\n"

START = """{tittel}

Alt dere trenger, ligger i denne mappa. Pakk ut hele ZIP-fila først.
Dere trenger Python 3 med NumPy og Matplotlib. Åpne en terminal i mappa og skriv

    python -m pip install -r requirements.txt

Velg én måte å jobbe på.

  Jupyter    Åpne {navn}.ipynb i VS Code eller JupyterLab.
             Oppgaven og koden står sammen.
  Python     Åpne mappa i VS Code og kjør {forste}.
             Hver uke har sin egen fil. Oppgaven står i {navn}.ipynb og på
             {nett}{navn}.html

Eksempelmålinger følger med, så alt kan kjøres med en gang.
{egne}
Funksjonene som regner og tegner, ligger i verktoy. Dere kan endre dem.
Start Python på nytt etterpå hvis dere bruker Jupyter.
"""
EGNE = """
Egne målinger
  1. Åpne robot/{navn}.py i Brick Studio og ta opp.
  2. Velg Lagre CSV og legg fila i mappa opptak.
  3. Skriv inn målene i maalinger.py, eller i cellen «Egne målinger» i notatboka,
     og bytt egne=False til egne=True.
"""
EGNE_VIDEO = """
Egne målinger
  Skriv tallene fra filmen i maalinger.py, eller i cellen «Egne målinger» i notatboka,
  og bytt egne=False til egne=True.
"""


def moduler(tekst, funnet):
    """Finn modulene et program trenger, også dem modulene henter selv."""
    for node in ast.parse(tekst).body:
        if isinstance(node, ast.ImportFrom):
            fil = ROT / "verktoy" / (node.module.removeprefix("verktoy.") + ".py")
            if fil.is_file() and fil not in funnet:
                funnet.append(fil)
                moduler(fil.read_text(encoding="utf-8"), funnet)
    return funnet


def lokal_tekst(tekst):
    """Gjør teksten på nettsiden om til teksten i notatboka."""
    tekst = re.sub(r"^::: \{\.nett\}\n.*?^:::\n", "", tekst, flags=re.M | re.S)
    tekst = re.sub(r"^::: \{\.maskin\}\n(.*?)^:::\n", r"\1", tekst, flags=re.M | re.S)
    tekst = re.sub(r"\[((?:[^\[\]]|\[[^\[\]]*\](?:\([^)]*\))?)*)\]\{\.nett\}", "", tekst)
    tekst = re.sub(r"\[((?:[^\[\]]|\[[^\[\]]*\](?:\([^)]*\))?)*)\]\{\.maskin\}", r"\1", tekst)
    tekst = re.sub(r"^(#+ .*?) \{#[\w-]+\}$", r"\1", tekst, flags=re.M)
    tekst = re.sub(r"(?<!!)\[([^\]]+)\]\(#[^)]*\)", r"\1", tekst)
    return re.sub(r"\]\(([\w/]+)\.md(#[^)]*)?\)", lambda m: f"]({NETT}{m[1]}.html{m[2] or ''})", tekst)


def notatbok(navn):
    celler = []

    def legg(tekst, kode=False):
        if tekst.strip():
            celle = dict(cell_type="code" if kode else "markdown", id=f"del-{len(celler)}",
                         metadata={}, source=tekst.strip().splitlines(keepends=True))
            celler.append(celle | (dict(outputs=[], execution_count=None) if kode else {}))

    deler = BLOKK.split(lokal_tekst((ROT / f"{navn}.md").read_text(encoding="utf-8")))
    for nr, tekst in enumerate(deler):
        if nr % 3 == 0:
            for avsnitt in re.split(r"^(?=## )", tekst, flags=re.M):
                legg(avsnitt)
        elif nr % 3 == 2:
            legg((ROT / "uker" / navn / f"{tekst}.py").read_text(encoding="utf-8").replace(SEDDEL, ""), kode=True)
    return json.dumps(dict(nbformat=4, nbformat_minor=5, cells=celler, metadata=dict(
        kernelspec=dict(display_name="Python 3", language="python", name="python3"))),
        indent=1, ensure_ascii=False) + "\n"


def innhold(navn):
    """Filnavn i pakken og innholdet i hver fil."""
    bok = notatbok(navn)
    filer = {f"{navn}.ipynb": bok}
    brukt = []
    for fil in sorted((ROT / "uker" / navn).glob("*.py"), key=lambda f: (len(f.stem), f.stem)):
        filer[fil.name] = fil
        moduler(fil.read_text(encoding="utf-8"), brukt)
    forste = next(f for f in filer if f.startswith("uke"))
    robot = ROT / "robot" / f"{navn}.py"
    tittel = (ROT / f"{navn}.md").read_text(encoding="utf-8").splitlines()[0].removeprefix("# ")
    egne = EGNE.format(navn=navn) if robot.is_file() else EGNE_VIDEO
    filer["Start her.txt"] = START.format(tittel=tittel, navn=navn, forste=forste, nett=NETT, egne=egne)
    if robot.is_file():
        filer[f"robot/{navn}.py"] = robot
        filer["opptak/Legg CSV-filene her.txt"] = "Lagre opptakene fra Brick Studio i denne mappa.\n"
    for fil in [ROT / "verktoy/__init__.py", *brukt, LESER, LESER.parents[1] / "LICENSE",
                *sorted((ROT / "verktoy").glob(f"sim_{navn}*.csv"))]:
        filer["verktoy/" + ("ctm_data-LICENSE.txt" if fil.name == "LICENSE" else fil.name)] = fil
    for fil in sorted((ROT / "verktoy/raadata").glob(f"sim_{navn}*.csv")):
        filer[f"verktoy/raadata/{fil.name}"] = fil
    for sti in re.findall(r"\]\(((?:bilder|ark)/[^)#]+)\)", bok):
        filer[sti] = ROT / sti
    filer["requirements.txt"] = "numpy\nmatplotlib\n"
    filer["CC-BY-SA-4.0.txt"] = ROT / "CC-BY-SA-4.0.txt"
    return filer


if __name__ == "__main__":
    if not LESER.is_file():
        raise SystemExit("Mangler CTM. Se byggeoppskriften i maalinger/README.md.")
    UT.mkdir(exist_ok=True)
    for mappe in sorted((ROT / "uker").iterdir()):
        with zipfile.ZipFile(UT / f"{mappe.name}.zip", "w", zipfile.ZIP_DEFLATED) as pakke:
            for navn, fil in innhold(mappe.name).items():
                data = fil.encode() if isinstance(fil, str) else fil.read_bytes()
                # Fast dato gjør at uendrede prosjekter gir den samme fila.
                post = zipfile.ZipInfo(f"{mappe.name}/{navn}", (2027, 1, 1, 0, 0, 0))
                post.compress_type, post.external_attr = zipfile.ZIP_DEFLATED, 0o644 << 16
                pakke.writestr(post, data)
