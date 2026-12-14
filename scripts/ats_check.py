"""Checagem de ATS de um CV em PDF: formato e cobertura de palavras-chave.

Uso:
  python ats_check.py --dados perfil/dados_cv.json --vaga vagas/empresa-cargo.json
  python ats_check.py caminho/do/CV.pdf --termos "sql, python, power bi"

Com --vaga, os termos vêm do campo "termos" e o PDF é achado pelo campo "pasta".

Precisa do poppler (pdftotext, pdfinfo) ou, na falta dele, do pacote pypdf (pip install pypdf).
Termo ausente só entra no CV se houver fato que o sustente em perfil/fatos.md.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys

from comum import carregar, nome_pdf, nome_seguro, pasta_saida
from gerar_cv import TITULOS


def ler_pdf(pdf):
    """Retorna (texto, número de páginas)."""
    if shutil.which("pdftotext") and shutil.which("pdfinfo"):
        def rodar(*cmd):
            return subprocess.run(cmd, check=True, capture_output=True).stdout.decode("utf-8", "replace")
        paginas = int(re.search(r"Pages:\s+(\d+)", rodar("pdfinfo", pdf)).group(1))
        return rodar("pdftotext", "-enc", "UTF-8", "-layout", pdf, "-"), paginas
    try:
        from pypdf import PdfReader
    except ImportError:
        sys.exit("Instale o poppler (pdftotext) ou rode: pip install pypdf")
    leitor = PdfReader(pdf)
    return "\n".join(p.extract_text() or "" for p in leitor.pages), len(leitor.pages)


def tem_termo(termo, texto):
    """Palavra inteira: "R" não casa com "Resumo", "Java" não casa com "JavaScript"."""
    partes = r"\s+".join(re.escape(p) for p in termo.lower().split())
    return re.search(r"(?<![\w+#])" + partes + r"(?![\w+#])", texto) is not None


def analisar(texto, paginas, termos):
    maiusculo = texto.upper()
    lang = "en" if TITULOS["en"][0].upper() in maiusculo else "pt"
    minusculo = texto.lower()
    return {
        "paginas": paginas,
        "caracteres": len(texto.strip()),
        "travessao": "—" in texto or "–" in texto,
        "email": bool(re.search(r"[\w.+-]+@[\w-]+\.\w+", texto)),
        "telefone": bool(re.search(r"\+?\d[\d ()-]{8,}\d", texto)),
        "linkedin": "linkedin.com/in/" in minusculo,
        "secoes_faltando": [t for t in TITULOS[lang] if t.upper() not in maiusculo],
        "presentes": [t for t in termos if tem_termo(t, minusculo)],
        "ausentes": [t for t in termos if not tem_termo(t, minusculo)],
    }


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Checagem de ATS de um CV em PDF.")
    ap.add_argument("pdf", nargs="?")
    ap.add_argument("--termos", default="", help="termos da vaga separados por vírgula")
    ap.add_argument("--vaga", help='arquivo da vaga, com "pasta" e "termos"')
    ap.add_argument("--dados", default="perfil/dados_cv.json")
    ap.add_argument("--saida", help="pasta raiz de saída")
    a = ap.parse_args()
    vaga = carregar(a.vaga) if a.vaga else {}
    termos = [t.strip() for t in a.termos.split(",") if t.strip()] or [str(t) for t in vaga.get("termos", [])]
    if not a.pdf:
        if not a.vaga:
            ap.error("informe o PDF ou --vaga")
        a.pdf = os.path.join(pasta_saida(a.saida), nome_seguro(vaga.get("pasta") or "Geral"),
                             nome_pdf(carregar(a.dados)["nome"]))
    texto, paginas = ler_pdf(a.pdf)
    r = analisar(texto, paginas, termos)
    sim = lambda v: "ok" if v else "FALTA"
    print("FORMATO")
    print("  páginas: %d%s | texto selecionável: %s" %
          (r["paginas"], " (ideal: até 2)" if r["paginas"] > 2 else "",
           "ok" if r["caracteres"] > 300 else "FALHA (PDF sem texto)"))
    print("  e-mail: %s | telefone: %s | LinkedIn: %s" % (sim(r["email"]), sim(r["telefone"]), sim(r["linkedin"])))
    print("  travessão: %s | seções ausentes: %s" %
          ("SIM" if r["travessao"] else "não", ", ".join(r["secoes_faltando"]) or "nenhuma"))
    if termos:
        print("PALAVRAS-CHAVE: %d de %d (%.0f%%)" %
              (len(r["presentes"]), len(termos), 100.0 * len(r["presentes"]) / len(termos)))
        print("  presentes: " + (", ".join(r["presentes"]) or "nenhuma"))
        print("  ausentes:  " + (", ".join(r["ausentes"]) or "nenhuma"))


if __name__ == "__main__":
    main()
