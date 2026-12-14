---
name: faixa-salarial
description: Estima piso, médio e teto salarial (CLT e referência PJ) de uma vaga, com fontes públicas, e sugere pretensão. Use quando a pessoa perguntar "quanto paga", "faixa", "piso e teto" ou "pretensão", ou depois de gerar o CV de uma vaga.
---

# Faixa salarial

Curto, em português. **Nunca invente número.** Sem fonte, diga que não achou.

## 1. Vaga
Cargo, nível, área, contrato, local e regime, benefícios. Se a vaga informa a faixa, ela é a fonte principal. Só o link do Indeed: use `get_job_details`, se houver o conector.

## 2. Pesquisa (até 3 buscas, nesta ordem)
1. Dado da própria empresa para o cargo (Glassdoor, Indeed).
2. Base pública por cargo e região (Salario.com.br, CAGED).
3. Guia salarial do ano mais recente (Robert Half, Michael Page, Hays ou o da área). Diga quando o cargo não for o mesmo.

Página bloqueada: use o resumo da busca e marque a fonte como **fraca**. Busque só por cargo, empresa e região: não envie dados da pessoa a sites e não preencha nada.

## 3. Faixa
- CLT mensal: piso, médio e teto, em R$ mil, arredondados em 0,5.
- Ajuste pelo dado da empresa quando houver.
- PJ de referência = CLT x 1,4 a 1,6. É só referência; confirme com a pessoa antes de usar um número PJ.
- Confiança: **alta** (a vaga ou a empresa informam), **média** (dado da empresa para cargo parecido), **baixa** (só dado de mercado).
- Fora do Brasil, use a moeda e o regime locais e não aplique a referência PJ.

## 4. Pretensão
Use o piso registrado em `perfil/fatos.md`. Sem piso, sugira o médio e pergunte o piso.
- Teto abaixo do piso: avise "paga abaixo do piso" e sugira o piso, dizendo que pode travar a vaga.
- Piso dentro da faixa: o maior entre o médio e o piso da pessoa.
- Faixa inteira acima do piso: o médio.

## Saída
`Faixa CLT: R$ X a Y mil (médio Z) | PJ ref.: R$ A a B mil | Pretensão: R$ P mil (sugerida) | Confiança: baixa/média/alta`

Depois, tabela curta: fonte, link, valor, data. Grave a pretensão em `candidaturas.md` e, se houver, a faixa na lista do dia. É estimativa, não garantia.
