---
legacyVerification: {"status": "verified", "products": "ChatGPT Web / App móvel / App de desktop; CLI e IDE servem apenas para preparação e testes, sem interface de gerenciamento", "checkedAt": "2026-11-19"}
title: Automations e Scheduled tasks
description: Execute no ChatGPT tarefas já verificadas, por horário ou por eventos de Apps compatíveis.
locale: pt
source_locale: zh-CN
source_revision: 'f31f352'
translation_status: draft
translated_at: '2026-12-22'
---

As Automations podem ser executadas por horário ou, em contas elegíveis, disparadas por eventos de Apps compatíveis. Servem para relatórios periódicos, acompanhamento contínuo e fluxos de eventos delimitados; ainda assim, não equivalem a um webhook qualquer nem a uma automação genérica de CI.

![Ilustração: uma esteira em laço sob um grande relógio e um calendário — um cartão de tarefa verificada roda no horário e gera um relatório; o revisor humano lê, aprova e pode pausar a qualquer momento](/illustrations/pt/automations-schedule.webp)

## Primeiro, avalie se é adequada

| Adequada | Inadequada |
|---|---|
| Fontes de entrada estáveis e resultado que pode ser revisado | O problema precisa ser redefinido a cada execução |
| Acionada por horário/intervalo ou por eventos de Apps compatíveis | Qualquer webhook personalizado ou eventos de repositório não suportados |
| Verificações somente leitura, resumos e rascunhos | Mesclar a branch principal ou excluir dados em massa sem supervisão |
| Condições claras de «sem mudanças» e de parada | Repetir indefinidamente após uma falha |

## Onde gerenciar atualmente

- Crie e gerencie nas entradas atualmente disponíveis no ChatGPT Web, no celular ou no app de desktop; a entrada específica depende da conta, do plano e do andamento da liberação.
- O Codex CLI e a extensão de IDE não têm interface de gerenciamento de Scheduled; são adequados para testar primeiro o prompt, a Skill ou o script.
- O app de desktop pode deixar a tarefa usar um projeto local ou um worktree isolado, mas o computador precisa estar ligado, o app em execução e o projeto ainda no disco.
- As tarefas agendadas na Web podem usar contexto enviado, ferramentas conectadas, Skills e Plugins, mas não acessam diretamente pastas da sua máquina.

## Três limites de acionamento

| Tipo | Exemplo | Entrada adequada |
|---|---|---|
| Por horário | Gerar um relatório toda segunda-feira | Scheduled task |
| Evento de App compatível | Review, comentário, atualização de commit ou merge de PR no GitHub; eventos já suportados de Gmail/Slack etc. | Automation / Team Task, conforme o menu atual de conectores |
| Qualquer evento de repositório/sistema | Webhook personalizado, qualquer pipeline de push | CI, GitHub Actions, webhook ou SDK |

## Neste conjunto de páginas

- [Guia completo de tarefas agendadas](/pt/skills/automations/scheduled-tasks/): escolha o modo de execução, escreva um prompt durável e defina permissões e critérios de aceitação.

## Fontes oficiais

- [OpenAI: Scheduled tasks](https://learn.chatgpt.com/docs/automations)
- [OpenAI: What’s new](https://learn.chatgpt.com/docs/whats-new)
