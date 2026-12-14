"""Troca o nome do kit em todos os arquivos.

Uso: python scripts/renomear.py "Novo Nome" novo-slug
O nome atual vem de .claude-plugin/plugin.json.
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def main():
    if len(sys.argv) != 3 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", sys.argv[2]):
        sys.exit(__doc__)
    nome, slug = sys.argv[1], sys.argv[2]
    manifesto = json.loads((RAIZ / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    antigo_slug, antigo_nome = manifesto["name"], manifesto["displayName"]
    for f in RAIZ.rglob("*"):
        if ".git" in f.parts or f.suffix not in (".md", ".json"):
            continue
        texto = f.read_text(encoding="utf-8")
        novo = texto.replace(antigo_slug, slug).replace(antigo_nome, nome)
        if novo != texto:
            f.write_text(novo, encoding="utf-8", newline="\n")
            print(f.relative_to(RAIZ))


if __name__ == "__main__":
    main()
