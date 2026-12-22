---
legacyVerification: {"status": "verified", "products": "App / CLI / IDE / Cloud", "basis": "A documentação de Skills no runtime atual do Codex ainda tem `SKILL.md` como arquivo central e permite estender com scripts e referências sob demanda; esta página foca na divisão de responsabilidades dos diretórios, sem amarrar a entradas voláteis do produto.", "checkedAt": "2026-11-19"}
title: Anatomia de um Skill
description: Papéis e exemplos de SKILL.md, references/, assets/, scripts/ e agents/openai.yaml.
locale: pt
source_locale: zh-CN
source_revision: 'ffaf96d'
translation_status: draft
translated_at: '2026-12-22'
---

Na primeira vez que se olha um diretório Skill, a sensação comum é «reconheço as pastas, mas não sei por que estão assim».

Esta página explica como separar «fluxo principal, documentação longa, templates e scripts», em vez de empilhar tudo num arquivo só.

Fica mais fácil de ler, alterar e reutilizar — e menos propenso a virar bagunça.


![Ilustração: uma pasta aberta como um arquivo em camadas, com o cartão de instruções no topo e gavetas de referências, modelos e scripts; o assistente carrega só a camada necessária](/illustrations/pt/skills-anatomy.webp)

## Estrutura de diretórios

```text
my-skill/
├── SKILL.md          # obrigatório
├── scripts/          # opcional: passos determinísticos
├── references/       # opcional: documentação longa de referência
├── assets/           # opcional: modelos, imagens e recursos de saída
└── agents/
    └── openai.yaml   # opcional: UI metadata, dependências MCP e política de chamada
```

## O que cada camada faz

- `SKILL.md`: manual principal — diga ao Codex «o que é, quando usar, quais passos»
- `references/`: armário de material longo — não force todo o informações de contexto no arquivo principal
- `assets/`: templates, imagens e recursos de saída; só são lidos ou copiados quando a tarefa precisa
- `scripts/`: passos determinísticos vão para script — não dependa só de linguagem natural
- `agents/openai.yaml`: metadados de produto opcionais, que podem declarar a apresentação na UI, as dependências MCP e a política de chamada implícita

No início, um único `SKILL.md` basta.
Quando realmente ficar complexo, aí separe `references/`, `assets/`, `scripts/`; quando precisar de metadados de produto, acrescente `agents/openai.yaml`.

## Carregar conforme a necessidade, não tudo de uma vez

Um Skill fácil de manter costuma ter três camadas:

| Camada | Conteúdo | Quando usar |
|---|---|---|
| Metadados | Nome, descrição e situações de acionamento | Ajudam o Codex a decidir se deve usar o Skill |
| Instruções principais | Etapas obrigatórias, proibições e definição de conclusão | Ler primeiro quando o Skill for acionado |
| Arquivos auxiliares | assets, referências, scripts e exemplos | Abrir ou executar somente quando a tarefa precisar |

Assim, a descrição de acionamento permanece curta no uso cotidiano; os detalhes só são carregados durante a execução. Essa divisão se torna mais importante conforme aumenta o número de Skills.

## Exemplo mínimo de SKILL.md

```md
---
name: pr-review
description: Revisa o diff do branch atual em relação a main, marca riscos e lacunas de teste. Use quando o usuário pedir review, revisão de PR ou checagem antes do merge.
---

## Passos
1. Obter o diff em relação a main
2. Classificar por arquivo: erro lógico, segurança, performance, testes
3. Emitir lista por gravidade: bloqueante / sugestão / nit
4. Não fazer push nem merge automaticamente
```

## Equívocos comuns

### 1. Criar todos os diretórios desde o começo

Muitos bons Skills começam só com `SKILL.md`; outros diretórios aparecem conforme a reutilização cresce.

### 2. `references/` existe só para «colocar mais conteúdo»

O ponto não é «colocar mais», e sim tirar do fluxo principal o que não precisa ocupar atenção o tempo todo — ler sob demanda.

### 3. Evite `scripts/` se puder

Se um passo já deve ser estável, determinístico e repetível, script costuma ser mais confiável do que descrever sempre em linguagem natural.

## Papel de cada diretório

| Diretório | Uso |
|---|---|
| `SKILL.md` | Fluxo principal, condições de disparo, proibições |
| `references/` | Documentos longos, normas, APIs |
| `assets/` | Templates de saída, imagens e recursos que precisam ser copiados |
| `scripts/` | Comandos e checagens determinísticos |
| `agents/openai.yaml` | UI metadata, dependências e política de chamada; use o schema oficial |

## Quando separar diretórios

Use esta ordem para decidir:

1. O fluxo principal já está longo demais para a primeira leitura?
2. Há um bloco grande de material que não precisa ser lido toda vez?
3. Há um formato de saída fixo que se repete?
4. Algum passo já está estável o bastante para virar script?

Se um ou dois desses pontos forem «sim», comece a separar.

## De template a Skill

Muitas equipas não começam por desenhar um Skill; começam por um Prompt que copiam repetidamente. Ele pode evoluir por etapas:

| Etapa | Forma | Quando evoluir |
|---|---|---|
| Prompt único | Conversa atual | Usa-se só uma vez |
| Template | Biblioteca de Prompts ou docs da equipe | tarefas parecidas repetem-se, mas os passos ainda mudam |
| Skill de arquivo único | Um `SKILL.md` | Processo estável e gatilho claro |
| Diretório Skill completo | `SKILL.md` + `assets/` + `references/` + `scripts/`, e `agents/openai.yaml` se necessário | Formato de saída, referências longas e checks determinísticos estabilizaram |

Não transformes cada template em Skill. Vale a pena quando há repetição, critérios de sucesso claros e acordo da equipe.

## Componentes reutilizáveis comuns

| Componente | Serve para |
|---|---|
| Instrução principal | Gatilhos, passos, proibições, definição de concluído |
| Templates | Saída de review PR, estrutura de documento, relatório de risco |
| Referências | Normas de código, glossário, regras de domínio, notas API |
| Scripts | Complexidade, links, cobertura, formatação |

Um bom Skill não é só um Prompt mais longo: separa trabalho reutilizável em partes legíveis, testáveis e manuteníveis.

Primeiro faça o `SKILL.md` funcionar; quando ficar complexo de verdade, extraia material, templates e scripts aos poucos.

Exercício completo: [Criar seu primeiro Skill](/pt/skills/create-your-first-skill/).

:::note[Diretórios personalizados da equipe]
Se o repositório já usa `templates/`, pode continuar como convenção da equipe, mas não o apresente como camada padrão oficial do Codex; ao distribuir para fora, prefira colocar em `assets/` e indique o caminho no `SKILL.md`.
:::

## Fontes oficiais

- [OpenAI: Build skills](https://learn.chatgpt.com/docs/build-skills)
