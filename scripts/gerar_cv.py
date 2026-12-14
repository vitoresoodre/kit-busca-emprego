"""Gera o CV em PDF (coluna única, texto selecionável) a partir de um arquivo de dados.

Uso:
  python gerar_cv.py perfil/dados_cv.json
  python gerar_cv.py perfil/dados_cv.json --vaga vagas/empresa-cargo.json

O nome da pasta vem do campo "pasta" do arquivo da vaga (assim texto de vaga não passa pelo shell).

Saída: <saida>/<nome-pasta>/CV_<Nome>.pdf, onde <saida> é --saida, a variável CV_SAIDA ou ./saida.
O PDF é gerado pelo Edge, Chrome ou Chromium instalado. Se não for achado, defina CV_NAVEGADOR
com o caminho do executável.
"""
import argparse
import html
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from comum import carregar, mesclar, nome_pdf, nome_seguro, pasta_saida

TITULOS = {
    "pt": ["Resumo profissional", "Competências técnicas", "Experiência profissional",
           "Formação acadêmica", "Certificações", "Idiomas"],
    "en": ["Professional summary", "Technical skills", "Professional experience",
           "Education", "Certifications", "Languages"],
}

CSS = """
@page { size: A4; margin: 13mm 16mm; }
body { font-family: Calibri, 'Segoe UI', Arial, sans-serif; font-size: 10.5pt; color: #222; line-height: 1.32; margin: 0; font-variant-ligatures: none; }
h1 { font-size: 20pt; margin: 0; color: #111; }
.role { font-size: 11pt; font-weight: bold; color: #1A4D8F; margin: 2px 0; }
.contact { font-size: 9.5pt; margin-bottom: 4px; }
h2 { font-size: 11pt; text-transform: uppercase; color: #1A4D8F; border-bottom: 1px solid #999; margin: 10px 0 4px; padding-bottom: 1px; }
p { margin: 0 0 4px; }
ul { margin: 2px 0 6px; padding-left: 16px; }
li { margin: 0 0 2px; }
.job { display: flex; justify-content: space-between; font-weight: bold; margin-top: 6px; break-after: avoid; }
.job .t { font-weight: normal; }
"""


def e(s):
    return html.escape(str(s))


def montar_html(d):
    faltam = [k for k in ("nome", "cargo", "contato", "resumo", "experiencia") if not d.get(k)]
    if faltam:
        sys.exit("Faltam campos no arquivo de dados: " + ", ".join(faltam))
    lang = d.get("idioma", "pt")
    h = TITULOS.get(lang, TITULOS["pt"])
    o = ["<!DOCTYPE html><html lang='%s'><head><meta charset='utf-8'>" % e(lang),
         "<title>CV %s</title><style>%s</style></head><body>" % (e(d["nome"]), CSS),
         "<h1>%s</h1><div class='role'>%s</div>" % (e(d["nome"]), e(d["cargo"])),
         "<div class='contact'>%s</div>" % e(d["contato"])]

    def lista(titulo, itens):
        if itens:
            o.append("<h2>%s</h2><ul>%s</ul>" % (titulo, "".join("<li>%s</li>" % i for i in itens)))

    o.append("<h2>%s</h2>" % h[0] + "".join("<p>%s</p>" % e(p) for p in d["resumo"]))
    lista(h[1], ["<b>%s:</b> %s" % (e(c["grupo"]), e(c["itens"])) for c in d.get("competencias", [])])
    o.append("<h2>%s</h2>" % h[2])
    for x in d["experiencia"]:
        o.append("<div class='job'><span>%s <span class='t'>| %s</span></span><span>%s</span></div><ul>"
                 % (e(x["empresa"]), e(x["cargo"]), e(x["periodo"])))
        o.append("".join("<li>%s</li>" % e(b) for b in x.get("bullets", [])) + "</ul>")
    lista(h[3], [" | ".join(e(f[k]) for k in ("curso", "instituicao", "ano") if f.get(k))
                 for f in d.get("formacao", [])])
    lista(h[4], [e(c) for c in d.get("certificacoes", [])])
    if d.get("idiomas"):
        o.append("<h2>%s</h2><p>%s</p>" % (h[5], e(d["idiomas"])))
    o.append("</body></html>")
    return "".join(o)


def achar_navegador():
    candidatos = [os.environ.get("CV_NAVEGADOR")]
    for var in ("ProgramFiles(x86)", "ProgramFiles", "LOCALAPPDATA"):
        base = os.environ.get(var)
        if base:
            candidatos.append(os.path.join(base, "Microsoft", "Edge", "Application", "msedge.exe"))
            candidatos.append(os.path.join(base, "Google", "Chrome", "Application", "chrome.exe"))
    candidatos += ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                   "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"]
    candidatos += [shutil.which(n) for n in ("google-chrome", "chromium", "chromium-browser", "microsoft-edge", "chrome", "msedge")]
    for c in candidatos:
        if c and os.path.isfile(c):
            return c
    sys.exit("Não achei Edge, Chrome ou Chromium. Defina a variável CV_NAVEGADOR com o caminho do executável.")


def gerar_pdf(conteudo_html, pdf):
    navegador = achar_navegador()
    with tempfile.TemporaryDirectory(prefix="cv_", ignore_cleanup_errors=True) as tmp:
        fonte = Path(tmp) / "cv.html"
        fonte.write_text(conteudo_html, encoding="utf-8")
        novo = os.path.join(tmp, "cv.pdf")
        subprocess.run([navegador, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        "--user-data-dir=" + os.path.join(tmp, "perfil-navegador"),
                        "--print-to-pdf=" + novo, fonte.as_uri()],
                       check=True, capture_output=True, timeout=120)
        if not os.path.isfile(novo):
            sys.exit("O navegador não gerou o PDF. O anterior, se existia, foi mantido.")
        try:
            shutil.move(novo, pdf)  # só troca o antigo depois que o novo existe
        except PermissionError:
            sys.exit("Não consegui gravar o PDF. Feche o arquivo e tente de novo.")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Gera o CV em PDF.")
    ap.add_argument("dados", help="arquivo base com os dados da pessoa (.json ou .yaml)")
    ap.add_argument("--vaga", help="arquivo com os campos que mudam para a vaga")
    ap.add_argument("--nome-pasta", help='substitui o campo "pasta" da vaga; padrão: Geral')
    ap.add_argument("--saida", help="pasta raiz de saída")
    a = ap.parse_args()

    vaga = carregar(a.vaga) if a.vaga else {}
    dados = mesclar(carregar(a.dados), vaga)
    conteudo = montar_html(dados)
    destino = os.path.join(pasta_saida(a.saida), nome_seguro(a.nome_pasta or vaga.get("pasta") or "Geral"))
    os.makedirs(destino, exist_ok=True)
    pdf = os.path.join(destino, nome_pdf(dados["nome"]))
    gerar_pdf(conteudo, pdf)
    if "—" in conteudo or "–" in conteudo:
        print("AVISO: o texto tem travessão; troque por hífen, vírgula ou ponto.")
    print(pdf)


if __name__ == "__main__":
    main()
