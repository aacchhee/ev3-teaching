"""Vis det bygde nettstedet lokalt med støtte for CTMs Python-arbeider."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class Side(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cross-Origin-Opener-Policy", "same-origin")
        self.send_header("Cross-Origin-Embedder-Policy", "require-corp")
        super().end_headers()


if __name__ == "__main__":
    mappe = Path(__file__).resolve().parent / "_site"
    if not (mappe / "valg.html").is_file():
        raise SystemExit("Mangler _site. Se byggeoppskriften i maalinger/README.md.")
    with ThreadingHTTPServer(("127.0.0.1", 4173), partial(Side, directory=mappe)) as server:
        print("Åpne http://127.0.0.1:4173/valg.html i nettleseren. Avslutt med Ctrl+C.")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
