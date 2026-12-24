"""Provoca cada erro de verdade e confere se a solução funciona.

Para cada arquivo em erros/:
  1. roda o exemplo_errado e confere se o Python mostra o erro esperado;
  2. confere se só aquele arquivo reconhece a mensagem;
  3. roda o exemplo_certo e confere se termina sem erro.

Uso: python testar.py   (Python 3.10 ou mais novo)
"""
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ERROS = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((Path(__file__).parent / "erros").glob("*.json"))]


def rodar(codigo):
    with tempfile.TemporaryDirectory() as pasta:
        (Path(pasta) / "programa.py").write_text(codigo, encoding="utf-8")
        ambiente = {**os.environ, "PYTHONIOENCODING": "utf-8", "NO_COLOR": "1"}
        r = subprocess.run([sys.executable, "programa.py"], cwd=pasta, env=ambiente,
                           capture_output=True, text=True, encoding="utf-8", timeout=20)
        return r.returncode, r.stderr


def main():
    falhas = 0
    for erro in ERROS:
        codigo, saida = rodar(erro["exemplo_errado"])
        ultima = saida.strip().splitlines()[-1] if saida.strip() else ""
        reconhecem = [e["id"] for e in ERROS if re.match(e["padrao"], ultima)]
        certo, saida_certo = rodar(erro["exemplo_certo"])
        ok = codigo != 0 and reconhecem == [erro["id"]] and certo == 0
        print("OK   " if ok else "FALHA", erro["id"])
        if not ok:
            falhas += 1
            print("   mensagem:", ultima, "\n   reconhecido por:", reconhecem, "\n   exemplo certo:", saida_certo or "sem erro")
    print(f"\n{len(ERROS) - falhas} de {len(ERROS)} passaram")
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
