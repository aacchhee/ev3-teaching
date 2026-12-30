"""Kontroller den ferdige CTM-utgaven før publisering på GitHub Pages."""
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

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
        if url.scheme or url.netloc:
            continue
        sti = (fil.parent / unquote(url.path)).resolve() if url.path else fil
        if sti.is_dir():
            sti = sti / "index.html"
        assert sti.is_relative_to(rot) and sti.is_file(), (fil, sti)
        if url.fragment and sti in sider:
            assert sider[sti].find(id=unquote(url.fragment)), (fil, url)

tabeller = sider[rot / "index.html"].select("main table a[href]")
lenker = {(rot / a["href"]).resolve() for a in tabeller}
for navn, startuke in prosjekter.items():
    uker = range(startuke, startuke + (5 if startuke == 10 else 3))
    oppgave = rot / f"{navn}.html"
    program = rot / "nett" / f"{navn}.html"
    assert {oppgave, program} <= lenker, navn
    kapittel = sider[oppgave].find("main")
    assert kapittel.select_one("img[alt]"), oppgave
    assert kapittel.select_one(f'a[href$="nett/{navn}.html"]'), oppgave
    overskrifter = [h.get_text(strip=True).split(" · ")[0] for h in kapittel.select("h2")
                    if h.get_text(strip=True).startswith("Uke ")]
    assert overskrifter == [f"Uke {uke}" for uke in uker], oppgave
    assert kapittel.select_one('details:not([open]) a[href="https://creativecommons.org/licenses/by-sa/4.0/"]'), oppgave
    # Kontroller selve kodevinduet, ikke bare at hjelpekoden finnes på siden.
    markor = "globalThis.qpyodideCellDetails = "
    skript = next(s for s in sider[program].select("script") if markor in s.get_text())
    celler, _ = json.JSONDecoder().raw_decode(skript.get_text().split(markor, 1)[1])
    side = Path("nett", f"{navn}.qmd").read_text(encoding="utf-8")
    programmer = [navn, *re.findall(r'program="(\w+)"', side)]
    assert len(set(programmer)) == len(programmer) == len(uker), navn
    vinduer = [c for c in celler if c["code"].startswith("ny_runde()")]
    assert len(vinduer) == len(uker), navn
    assert sider[program].select_one(f'a[download][href$="/{navn}.ipynb"]'), program
    bok = json.loads((rot / "notatboker" / f"{navn}.ipynb").read_text(encoding="utf-8"))
    assert bok["nbformat"] == 4
    deler = ["".join(c["source"]) for c in bok["cells"]]
    kapitler = [i for i, tekst in enumerate(deler) if tekst.startswith("### Uke ")]
    assert len(kapitler) == len(uker), navn
    for uke, eksempel, vindu, i in zip(uker, programmer, vinduer, kapitler):
        start = Path("kode", f"{eksempel}.py").read_text(encoding="utf-8").strip()
        assert all(uttrykk not in start for uttrykk in ("raise ", "plt.", "uke =")), eksempel
        assert vindu["code"].strip() == "ny_runde()\n" + start, eksempel
        assert "csv" in vindu["options"].get("files", {}).get("extensions", []), eksempel
        assert deler[i].startswith(f"### Uke {uke} · "), eksempel
        assert deler[i+1] == re.sub(r"^from (?!numpy )\w+ import .*\n", "", start, flags=re.M).strip().replace(
            'kilde = "raa"', 'kilde = "sim"'), eksempel
        if navn != "fjellkartlegging":
            assert kapittel.select_one(f'a[href$="nett/{navn}.html#uke-{uke}"]'), eksempel
            assert kapittel.select_one(f'a[href$="kode/{eksempel}.py"]'), eksempel
assert (rot / "coi-serviceworker.js").is_file()
print(f"Kontrollert {len(sider)} sider og {len(prosjekter)} interaktive prosjekter.")
