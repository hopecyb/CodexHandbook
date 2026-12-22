---
title: Roteiro de aplicações de IA
description: Distingue artigos científicos, lançamentos de produtos, artigos de engenharia e sugestões de aprendizagem do autor, ligando cada tema à prática.
locale: pt
source_locale: zh-CN
source_revision: '95054c7'
translation_status: draft
translated_at: '2026-12-22'
prev: false
next:
  link: /pt/ai-roadmap/timeline/
  label: Índice de eventos e temas
verification:
  kind: source-checked
  checkedAt: "2026-11-19"
  summary: Os eventos do roteiro continuam organizados por fontes primárias; foi acrescentada uma entrada para as mudanças atuais de produto, para que a história dos temas não seja confundida com um registro de atualizações.
  evidence:
    - label: OpenAI Changelog
      href: https://learn.chatgpt.com/docs/changelog
    - label: OpenAI What's new
      href: https://learn.chatgpt.com/docs/whats-new
---

Este mapa separa eventos públicos verificáveis de sugestões de aprendizagem. **As datas referem-se apenas aos artigos científicos, anúncios ou textos da tabela. Não indicam automaticamente quando um conceito surgiu, se difundiu no setor ou atingiu maturidade.** Diferentes técnicas podem ser usadas em conjunto; a cronologia não é uma ordem de aprendizagem obrigatória.

Cada página temática oferece fontes primárias, limites de aplicação e um exercício do site. Conferir fontes não é o mesmo que executar software. As URLs originais são mantidas; o ano ou mês no endereço pode diferir da data corrigida do evento. Siga a data indicada no texto.

## Onde acompanhar as mudanças atuais de produto

Esta página é um roteiro de temas e eventos públicos, **não um registro de atualizações de produto de 2026**. Em 2026-11-19, os produtos atuais incluíam ainda capacidades como GPT‑6.2 Sol/Astra, Hooks GA, Automations/Team Tasks disparados por eventos de Apps compatíveis, Record & Replay, Appshots, annotations no navegador e acesso remoto pelo celular. Planos, regiões, clientes e maturidade variam, e este roteiro sozinho não permite saber se a sua conta tem acesso.

- Escolha de modelo: [como escolher modelos no ChatGPT e no Codex](/pt/guide/reference/model-selection/)
- Automação: [Scheduled tasks](/pt/skills/automations/)
- Novidades oficiais: [Changelog](https://learn.chatgpt.com/docs/changelog) · [What’s new](https://learn.chatgpt.com/docs/whats-new)
- Páginas oficiais das novas capacidades: [Hooks](https://learn.chatgpt.com/docs/hooks) · [Record & Replay](https://learn.chatgpt.com/docs/extend/record-and-replay) · [Appshots](https://learn.chatgpt.com/docs/appshots)

Confira os fatos de produto nas entradas datadas acima; a cronologia abaixo continua servindo apenas à história dos temas e à navegação de estudo.

![Roteiro de engenharia de aplicações de IA: Harness Engineering, Skills, engenharia de contexto, colaboração multiagente, uso de ferramentas, MCP, chamadas de função, engenharia de prompts e RAG em ordem cronológica inversa, com as mesmas datas da tabela abaixo](/illustrations/pt/roadmap-ai-application.webp)

## Eventos verificáveis

| Data | Tipo | Tema e evento específico |
|---|---|---|
| 2026-02-11 | Artigo de engenharia | [Harness Engineering (engenharia do ambiente de execução)](/pt/ai-roadmap/timeline/2026-02-harness-engineering/): Artigo de engenharia sobre Harness Engineering |
| 2025-10-16 | Artigo de engenharia | [Skills (habilidades)](/pt/ai-roadmap/timeline/2026-04-skills/): Apresentação pública de Agent Skills |
| 2025-09-29 | Artigo de engenharia | [Context Engineering (engenharia de contexto)](/pt/ai-roadmap/timeline/2025-09-context-engineering/): Artigo sobre engenharia de contexto |
| 2025-06-13 | Artigo de engenharia | [Multi-agent (colaboração entre agentes)](/pt/ai-roadmap/timeline/2025-06-multi-agent/): Artigo de engenharia sobre um sistema de pesquisa multiagente |
| 2025-03-11 | Lançamento de produto | [Tool Use (uso de ferramentas)](/pt/ai-roadmap/timeline/2025-03-tool-use/): Anúncio das ferramentas para agentes |
| 2024-11-25 | Publicação de protocolo | [MCP (protocolo de contexto de modelo)](/pt/ai-roadmap/timeline/2024-11-mcp/): Anúncio público do MCP |
| 2023-06-13 | Lançamento de produto | [Function Calling (chamadas de função)](/pt/ai-roadmap/timeline/2023-06-function-calling/): Anúncio do lançamento de Function Calling |
| 2022-11-30 | Lançamento de produto | [Prompt Engineering (engenharia de prompts)](/pt/ai-roadmap/timeline/2022-11-prompt-engineering/): Anúncio do lançamento do ChatGPT |
| 2020-05-22 | Publicação científica | [RAG (geração aumentada por recuperação)](/pt/ai-roadmap/timeline/2023-11-rag/): Artigo original sobre RAG e histórico de submissão |

## Projetos específicos

Leia os projetos seguintes separadamente, sem os ordenar por datas de lançamento inicial não confirmadas.

- [OpenSpec](/pt/ai-roadmap/timeline/2026-01-openspec/): A página oficial de lançamentos do projeto documenta v1.0.0 (The OPSX Release). Esta verificação não infere dessa versão a data do primeiro lançamento do projeto nem mantém uma data inicial no npm sem confirmação nas evidências analisadas.
- [OpenClaw](/pt/ai-roadmap/timeline/2026-01-openclaw/): Esta página usa o repositório oficial do OpenClaw como fonte da identidade e descrição do projeto. Não foi obtida evidência suficiente para confirmar o primeiro lançamento; por isso, essa data não é apresentada.

## Escolher um exercício para a tarefa atual

- Primeira utilização: comece pelo [percurso de iniciante](/pt/guide/learning-paths/); não precisa de estudar toda a cronologia antes.
- Melhorar instruções: use os [materiais de comparação de prompts](/pt/prompts/comparison-lab/) para guardar saídas e pontuações. Este site ainda não tem uma conclusão medida sobre a eficácia dos modelos.
- Precisa de fontes: pratique a correspondência entre conclusões e evidências com o [artigo com fontes](/pt/cases/write-an-article/).
- Precisa de reutilização estável: escolha um [exemplo de Skill](/pt/skills/examples/) e confira entradas, limites e registro de verificação.
- Falhas de execução repetidas: use o [laboratório de recuperação](/pt/guide/reference/troubleshooting/failure-recovery-lab/) para ler registros e alterar uma variável de cada vez.

O valor de aprendizagem de cada tema depende da tarefa. Esta seção já não usa rótulos como «rising» ou «emerging» para dividir todo o setor em fases sem uma base comum de medição.
