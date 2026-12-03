"""Crea una wiki nueva a partir de la carpeta plantilla/.

Uso:
    python crear_wiki.py <carpeta_destino> "<tema de la wiki>"

Ejemplo:
    python crear_wiki.py ../mi-repositorio/Wiki-Mantenimiento "Mantenimiento de la línea de mecanizado"

Copia plantilla/ en el destino (que no debe existir todavía), pone el tema y la
fecha de hoy y crea las carpetas vacías RAW/, Entities/ y Concepts/.
"""
import datetime
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE / "plantilla"
FILLED = ("SCHEMA.md", "index.md", "log.md")


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    dest = Path(sys.argv[1]).resolve()
    topic = sys.argv[2].strip()
    if dest.exists():
        print(f"La carpeta {dest} ya existe: elige otra o bórrala antes.")
        return 1
    shutil.copytree(TEMPLATE, dest, ignore=shutil.ignore_patterns(".gitkeep", "__pycache__", "lint.json"))
    for sub in ("RAW", "Entities", "Concepts"):
        (dest / sub).mkdir(exist_ok=True)
    today = datetime.date.today().isoformat()
    for name in FILLED:
        f = dest / name
        text = f.read_text(encoding="utf-8").replace("{{TEMA}}", topic).replace("{{FECHA}}", today)
        f.write_text(text, encoding="utf-8", newline="")
    print(f"Wiki creada en {dest}")
    print("Siguiente paso: adapta la sección 5 de SCHEMA.md, mete los documentos en RAW/ y pide al agente que los indexe.")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
