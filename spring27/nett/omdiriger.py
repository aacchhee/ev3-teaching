"""Send gamle adresser videre til prosjektsidene."""
from pathlib import Path
from shutil import copyfile

rot = Path(__file__).resolve().parents[1] / "_site"
navn = {
    "A1": "fjellkartlegging", "A2": "lysfolger", "A3": "kjorelengde",
    "B1a": "merker_og_smuss", "B1b": "robotens_fart", "B2": "bilderekonstruksjon",
    "C1": "transportband", "C2": "bolger", "D1": "sorteringskarusell", "D3": "ferje",
}


def omdiriger(gammel, ny):
    fil = rot / f"{gammel}.html"
    fil.parent.mkdir(exist_ok=True)
    fil.write_text(f'''<!doctype html>
<html lang="nb"><meta charset="utf-8"><title>Robotprosjekter</title>
<script>location.replace("{ny}.html" + location.search + location.hash)</script>
<meta http-equiv="refresh" content="0; url={ny}.html">
<a href="{ny}.html">Gå til ny adresse</a></html>
''', encoding="utf-8")


for gammel, ny in navn.items():
    if (rot / f"{ny}.html").is_file():
        omdiriger(gammel, ny)
        omdiriger(f"nett/{gammel}", f"../{ny}")
        omdiriger(f"nett/{ny}", f"../{ny}")
        for fil in rot.glob(f"ark/{ny}*.pdf"):
            copyfile(fil, fil.with_name(fil.name.replace(ny, gammel, 1)))
if (rot / "utstyr/dreiefot.html").is_file():
    omdiriger("utstyr/h25", "dreiefot")
