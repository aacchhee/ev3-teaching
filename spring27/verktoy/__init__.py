"""Funksjonene som leser, regner på og tegner målingene i prosjektet."""
from pathlib import Path
import sys

# Modulene i mappa henter funksjoner fra hverandre.
sys.path.insert(0, str(Path(__file__).resolve().parent))
