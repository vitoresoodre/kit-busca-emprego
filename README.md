# Copiloto de Vagas

Plugin gratuito do Claude Code para quem procura emprego, em qualquer área. Ele guarda os seus fatos confirmados, gera um CV em PDF por vaga, checa o ATS, busca e compara vagas, estima a faixa salarial, prepara entrevistas e revisa posts.

## Requisitos
- Claude Code
- Python 3.9+
- Edge, Chrome ou Chromium (para gerar o PDF)
- poppler (`pdftotext`, `pdfinfo`) ou `pip install pypdf` (para a checagem de ATS)
- Opcional: conector do Indeed

## Conector do Indeed (opcional)
No Claude, abra **Configurações > Conectores**, procure **Indeed**, conecte e autorize com a sua conta. Depois, abra uma nova sessão do Claude Code. Sem o conector, o kit continua funcionando: mande o link ou cole o texto da vaga.

## Instalação local
    claude plugin marketplace add <caminho da pasta>
    claude plugin install copiloto-de-vagas@copiloto-de-vagas-local

Ou, só para uma sessão:

    claude --plugin-dir <caminho>

## Primeiro uso
1. Crie uma pasta só sua para a busca e abra o Claude Code nela.
2. Rode `/copiloto-de-vagas:perfil`, envie o seu CV e responda às perguntas.
3. Revise `perfil/fatos.md` e o PDF em `saida/Geral/`.
4. Peça um CV para uma vaga: `/copiloto-de-vagas:cv-por-vaga` com o link ou o texto.
5. Revise o PDF e candidate-se você mesmo. Depois, use `/copiloto-de-vagas:preparar-entrevista`.

Para mudar onde os PDFs são salvos, use a opção `--saida` ou a variável `CV_SAIDA`. Se o navegador não for encontrado, defina `CV_NAVEGADOR` com o caminho dele.

## Teste rápido com o exemplo
Na pasta do plugin (dados de uma pessoa fictícia; no macOS ou Linux pode ser `python3`):

    python scripts/gerar_cv.py templates/dados_cv.exemplo.json --vaga templates/vaga.exemplo.json

## Skills
Todas com o prefixo `/copiloto-de-vagas:`.

| Skill | O que faz |
|---|---|
| `perfil` | Cria a pasta de trabalho e o seu perfil baseado em fatos |
| `cv-por-vaga` | Gera o CV ajustado para uma vaga |
| `ats-check` | Checa formato e palavras-chave do PDF |
| `faixa-salarial` | Estima piso, médio, teto e pretensão, com fontes |
| `busca-vagas` | Busca vagas, descarta repetidas e salva a lista do dia |
| `compatibilidade` | Compara requisitos da vaga com os seus fatos |
| `preparar-entrevista` | Roteiro, simulação e registro |
| `revisor-de-post` | Crítica de posts por um revisor sem contexto |

## Agentes
| Agente | Modelo | O que faz |
|---|---|---|
| `copiloto-de-vagas:orquestrador` | Sonnet | Roda a busca completa, com até 5 CVs |
| `copiloto-de-vagas:leitor-de-vagas` | Haiku | Busca e lê vagas em volume |

## Trocar o nome do kit
Um comando atualiza o nome em todos os arquivos:

    python scripts/renomear.py "Novo Nome" novo-nome

## Limites
- Não se candidata, não preenche formulário e não envia mensagem por você.
- Não inventa experiência. Revise tudo antes de usar, porque a IA pode errar.
- A estimativa salarial não é garantia.
- O ATS é uma checagem aproximada e não garante passar na triagem.

## Privacidade
Os seus arquivos ficam na sua máquina, mas o conteúdo que o Claude lê é processado pelo Claude (serviço da Anthropic). As buscas de vagas vão ao Indeed ou à web. Não coloque a sua pasta de trabalho em repositório público.

## Autor
Criado por Vitor Eduardo Sodré Carneiro ([github.com/vitoresoodre](https://github.com/vitoresoodre), [linkedin.com/in/vitorsodre](https://linkedin.com/in/vitorsodre)). O kit é gratuito e foi criado para ajudar quem está procurando emprego.

## Licença
MIT. Veja `LICENSE`.
