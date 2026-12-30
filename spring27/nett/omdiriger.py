"""Behold bokmerker og nedlastingslenker fra de første utgavene av nettstedet."""
from pathlib import Path
from shutil import copyfile

rot = Path(__file__).resolve().parents[1] / "_site"
navn = {
    "A1": "fjellkartlegging", "A2": "lysfolger", "A3": "kjorelengde",
    "B1a": "merker_og_smuss", "B1b": "robotens_fart", "B2": "bilderekonstruksjon",
    "C1": "transportband", "C2": "bolger", "D1": "sorteringskarusell", "D3": "ferje",
}


def omdiriger(mappe, gammel, ny):
    if (mappe / f"{ny}.html").is_file():
        (mappe / f"{gammel}.html").write_text(f'''<!doctype html>
<html lang="nb"><meta charset="utf-8"><title>Robotprosjekter</title>
<script>location.replace("{ny}.html" + location.search + location.hash)</script>
<meta http-equiv="refresh" content="0; url={ny}.html">
<a href="{ny}.html">Gå til ny adresse</a></html>
''', encoding="utf-8")


for gammel, ny in navn.items():
    for mappe in (rot, rot / "nett"):
        omdiriger(mappe, gammel, ny)
    for monster in ("ark/{}*.pdf", "kode/{}.py", "kode/sim_{}*.csv", "kode/raadata/sim_{}*.csv"):
        for fil in rot.glob(monster.format(ny)):
            copyfile(fil, fil.with_name(fil.name.replace(ny, gammel, 1)))
omdiriger(rot / "utstyr", "h25", "dreiefot")
