import json, sys
from pathlib import Path
from . import __version__
from .core import analisar, DEMO, relatorio, grafico_svg
from .server import serve

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else ""
    if cmd in ("--version", "version"):
        print(f"ara297 {__version__}"); return 0
    if cmd == "demo":
        sys.stdout.write(relatorio(analisar(DEMO))); return 0
    if cmd == "analisar":
        if len(args) < 2:
            print("uso: ara297 analisar <experimentos.json>", file=sys.stderr); return 2
        sys.stdout.write(relatorio(analisar(json.loads(Path(args[1]).read_text(encoding="utf-8"))))); return 0
    if cmd == "grafico":
        svg = grafico_svg()
        if len(args) > 1: Path(args[1]).write_text(svg, encoding="utf-8")
        else: sys.stdout.write(svg)
        return 0
    if cmd == "serve":
        serve(); return 0
    print("ARA 297 · Futuro das Comunidades\nuso: ara297 demo | analisar <arquivo.json> | grafico [saida.svg] | serve | --version")
    return 2 if cmd else 0
