---
name: ats-check
description: Confere um CV em PDF para sistemas de triagem (ATS), com formato e cobertura de palavras-chave. Use quando a pessoa perguntar se o CV passa em ATS, quais palavras faltam, ou depois de gerar um CV.
---

# Checagem de ATS

    python "${CLAUDE_PLUGIN_ROOT}/scripts/ats_check.py" --dados perfil/dados_cv.json --vaga vagas/x.json

Os termos da vaga (ferramentas, métodos, certificações) vão no campo `termos` de `vagas/x.json`, **nunca na linha de comando**. Para um PDF avulso, passe só o caminho dele (formato); no macOS ou Linux pode ser `python3`.

Explique:
- **Formato**: páginas (até 2), texto selecionável, e-mail, telefone, LinkedIn, seções ausentes e travessão.
- **Cobertura**: presentes, ausentes e percentual.

Para cada termo ausente, procure em `perfil/fatos.md`:
- há fato: proponha onde incluir e gere de novo;
- não há: é lacuna. Pergunte se a pessoa tem essa experiência; sem confirmação, não entra.

A checagem é aproximada: não garante passar em nenhum ATS. Não encha o CV de palavras soltas.
