"""Kontroller den ferdige CTM-utgaven før publisering på GitHub Pages."""
import io
import json
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit
import zipfile

from bs4 import BeautifulSoup

rot = Path("_site").resolve()
prosjekter = {
    "fjellkartlegging": 1, "lysfolger": 1, "kjorelengde": 1,
    "merker_og_smuss": 4, "robotens_fart": 4, "bilderekonstruksjon": 4,
    "transportband": 7, "bolger": 7, "sorteringskarusell": 10, "ferje": 10,
}
sider = {}
for fil in [*rot.glob("*.html"), *rot.glob("utstyr/*.html"), *rot.glob("nett/*.html")]:
    side = BeautifulSoup(fil.read_text(encoding="utf-8"), "html.parser")
    if side.select_one('meta[http-equiv="refresh"]'):
        assert (fil.parent / side.a["href"]).is_file(), fil
        continue
    sider[fil] = side
    assert side.select_one('link[rel~="icon"][href]'), fil
    assert side.select_one('footer a[href="https://creativecommons.org/licenses/by-sa/4.0/"]'), fil

for fil, side in sider.items():
    for tag in side.select("a[href], link[href], img[src], script[src]"):
        url = urlsplit(tag.get("href") or tag.get("src") or "")
        for program in parse_qs(url.query).get("program", []):  # Åpnes i Brick Studio
            assert (rot / program.removeprefix("/ev3-teaching/")).is_file(), (fil, program)
        if url.scheme or url.netloc:
            continue
        sti = (fil.parent / unquote(url.path)).resolve() if url.path else fil
        if sti.is_dir():
            sti = sti / "index.html"
        assert sti.is_relative_to(rot) and sti.is_file(), (fil, sti)
        if url.fragment and sti in sider:
            assert sider[sti].find(id=unquote(url.fragment)), (fil, url)

# Bare regnestykket med måledata skal kjøres på siden. Robotkoden kopieres til Brick Studio.
assert sider[rot / "index.html"].select_one('main a[href$="ev3.html"]')
veiledning = sider[rot / "ev3.html"].find("main")
assert veiledning.select_one('a[href^="https://aacchhee.github.io/brickstudio/"]')
assert len(veiledning.select('pre.python')) == 3
assert len(veiledning.select('[id^="qpyodide-insertion-location-"]')) == 1

tabeller = sider[rot / "index.html"].select("main table a[href]")
lenker = {((rot / urlsplit(a["href"]).path).resolve(), urlsplit(a["href"]).fragment)
          for a in tabeller}


def kodevinduer(fil):
    markor = "globalThis.qpyodideCellDetails = "
    skript = next(s for s in sider[fil].select("script") if markor in s.get_text())
    return json.JSONDecoder().raw_decode(skript.get_text().split(markor, 1)[1])[0]


for navn, startuke in prosjekter.items():
    uker = range(startuke, startuke + (5 if startuke == 10 else 3))
    oppgave = rot / f"{navn}.html"
    assert {(oppgave, ""), (oppgave, f"python-{startuke}")} <= lenker, navn
    kapittel = sider[oppgave].find("main")
    assert kapittel.select_one("img[alt]"), navn
    assert kapittel.select_one('details:not([open]) a[href="https://creativecommons.org/licenses/by-sa/4.0/"]'), navn
    overskrifter = [h.get_text(strip=True).split(" · ")[0] for h in kapittel.select("h2")
                    if h.get_text(strip=True).startswith("Uke ")]
    assert overskrifter == [f"Uke {uke}" for uke in uker], navn

    # Alt i nettleseren: én celle med måling, ett program per uke og lenke til robotprogrammet.
    klargjoring, maalinger, *vinduer = kodevinduer(oppgave)
    assert klargjoring["options"]["context"] == "setup", navn
    assert "csv" in maalinger["options"]["files"]["extensions"] and maalinger["options"]["autorun"] == "true", navn
    assert kapittel.select_one("section#opptak #egne #qpyodide-insertion-location-2"), navn
    assert len(vinduer) == len(uker), navn
    robot = (rot / f"robot/{navn}.py").is_file()
    assert robot == (navn != "bolger"), navn
    for valg in (f'section#opptak a[target="_blank"][href$="program=/ev3-teaching/robot/{navn}.py"]', "#egne .opptak"):
        assert bool(kapittel.select_one(valg)) == robot, (navn, valg)
    assert bool(sider[oppgave].select_one('script[src$="opptak.js"]')) == robot, navn
    for nr, (uke, vindu) in enumerate(zip(uker, vinduer), 3):
        assert kapittel.select_one(f"section.level2[id^='uke-{uke}-'] .ukekode#python-{uke} "
                                   f"#qpyodide-insertion-location-{nr}"), (navn, uke)
        assert "files" not in vindu["options"], (navn, uke)

    # Alt på egen maskin: de samme programmene ligger i én ZIP-fil, i notatboka og som filer.
    nedlastinger = {a["href"] for a in kapittel.select("a[href$='.zip'], a[href$='.ipynb'], a[href$='.py']")
                    if not urlsplit(a["href"]).netloc}
    assert nedlastinger == {f"pakker/{navn}.zip"}, (navn, nedlastinger)
    with zipfile.ZipFile(io.BytesIO((rot / f"pakker/{navn}.zip").read_bytes())) as pakke:
        def les(fil):
            return pakke.read(f"{navn}/{fil}").decode("utf-8")
        bok = json.loads(les(f"{navn}.ipynb"))
        koder = ["".join(c["source"]) for c in bok["cells"] if c["cell_type"] == "code"]
        filer = [les(f) for f in ("maalinger.py", *(f"uke{uke}.py" for uke in uker))]
    vis = [v["code"].strip() for v in (maalinger, *vinduer)]
    assert koder == vis, navn
    assert [f.replace("from maalinger import maalinger\n", "").strip() for f in filer] == vis, navn
assert (rot / "coi-serviceworker.js").is_file()
print(f"Kontrollert {len(sider)} sider og {len(prosjekter)} prosjekter, på siden og i ZIP-filene.")
