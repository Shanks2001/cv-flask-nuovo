"""Genera la versione statica del sito Flask nella cartella dist/."""
import shutil
from pathlib import Path
from app import app

dist = Path("dist")
shutil.rmtree(dist, ignore_errors=True)
shutil.copytree("static", dist / "static")
risposta = app.test_client().get("/")
assert risposta.status_code == 200
(dist / "index.html").write_bytes(risposta.data)
print("Sito generato in dist/")
