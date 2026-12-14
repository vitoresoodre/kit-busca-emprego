"""Funções compartilhadas pelos scripts do kit."""
import copy
import json
import os
import re
import sys


CAMPOS_VAGA = ("cargo", "resumo", "competencias", "experiencia")


def carregar(caminho):
    """Lê um arquivo de dados .json (sem dependências) ou .yaml/.yml (precisa de PyYAML)."""
    with open(caminho, encoding="utf-8-sig") as f:
        if caminho.lower().endswith((".yaml", ".yml")):
            try:
                import yaml
            except ImportError:
                sys.exit("Para usar YAML instale o PyYAML (pip install pyyaml) ou use JSON.")
            return yaml.safe_load(f)
        return json.load(f)


def mesclar(base, ajuste):
    """Ajuste da vaga por cima dos dados base. Só estes campos mudam; nome e contato nunca."""
    dados = copy.deepcopy(base)
    dados.update({k: v for k, v in copy.deepcopy(ajuste or {}).items() if k in CAMPOS_VAGA})
    return dados


def nome_seguro(texto):
    """Transforma texto vindo de fora (ex.: nome de empresa) em nome de pasta ou arquivo seguro."""
    limpo = re.sub(r'[\\/:*?"<>|\x00-\x1f]+', " ", str(texto))
    limpo = re.sub(r"\s+", " ", limpo).strip(" .")
    limpo = limpo[:120].strip(" .")
    if re.fullmatch(r"(CON|PRN|AUX|NUL|COM\d|LPT\d)(\..*)?", limpo, re.I):
        limpo = "_" + limpo  # nomes reservados do Windows
    return limpo or "sem-nome"


def nome_pdf(nome):
    return "CV_%s.pdf" % nome_seguro(nome).replace(" ", "_")


def pasta_saida(opcao=None):
    """--saida, depois a variável CV_SAIDA, depois ./saida."""
    return os.path.abspath(opcao or os.environ.get("CV_SAIDA") or "saida")
