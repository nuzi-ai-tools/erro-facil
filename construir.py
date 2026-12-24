"""Junta os arquivos da pasta erros/ dentro de index.html.

Rode sempre que mudar ou criar um erro: python construir.py
"""
import json
from pathlib import Path

PASTA = Path(__file__).parent
INICIO = '<script id="dados" type="application/json">'
FIM = "</script>"


def main():
    erros = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((PASTA / "erros").glob("*.json"))]
    dados = json.dumps(erros, ensure_ascii=False).replace("<", "\\u003c")
    pagina = PASTA / "index.html"
    html = pagina.read_text(encoding="utf-8")
    comeco = html.index(INICIO) + len(INICIO)
    final = html.index(FIM, comeco)
    pagina.write_text(html[:comeco] + dados + html[final:], encoding="utf-8")
    print(f"{len(erros)} erros colocados em index.html")


if __name__ == "__main__":
    main()
