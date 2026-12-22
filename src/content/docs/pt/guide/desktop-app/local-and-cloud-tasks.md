---
title: Tarefas locais e Cloud
description: Alternar execução local e Cloud na App.
locale: pt
source_locale: zh-CN
source_revision: '084aaf2'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 70
legacyVerification: {"status": "verified", "products": "App", "basis": "A documentação atual do OpenAI Help Center (*ChatGPT Work and Codex* e *Using Codex with your ChatGPT plan*) distingue claramente local workflows e cloud tasks; esta página só resume, no contexto da App de desktop, o critério de que o local encaixa melhor com iteração rápida e Cloud com repositórios remotos e Tarefas longas.", "checkedAt": "2026-11-19"}
---

Aqui trata-se de onde a tarefa corre na App de desktop: na máquina local ou num ambiente remoto.

Na App, escolha o local de execução da tarefa:

- **Local**: ficheiros e ambiente da máquina; iteração rápida
- **Cloud**: ambiente na nuvem; adequado a repositórios remotos e tarefas longas

Conceitos: [Local e Cloud](/pt/guide/foundations/local-vs-cloud/) · Visão geral: [Web e Cloud](/pt/guide/web-and-cloud/)

Antes de alternar, confirme: as chaves devem aparecer nesse ambiente? A política de rede permite?

Se você passar uma tarefa do IDE para o Cloud (handoff), o contexto da conversa atual pode incluir alterações locais no código-fonte. Antes de delegar, confira o diff, os arquivos não rastreados e os secrets; não trate «ainda não foi commitado» como «não será enviado». Já quando você escolhe um repositório remoto na Web e inicia direto, o ponto de partida continua sendo o branch/commit remoto.

## Mal-entendidos frequentes

### 1. Estou na App de desktop — por que ainda distinguir local e Cloud?

Porque a App é só a entrada; não significa que todas as tarefas corram na sua máquina.

### 2. Qual escolher por defeito?

Na maioria dos casos, comece pelo local, principalmente porque:

- Os ficheiros estão no seu computador
- Os resultados são mais fáceis de inspecionar
- Em caso de erro, é mais fácil reverter

### 3. Quando considerar Cloud?

Situações comuns:

- A tarefa é longa
- Precisa de ligar a um ambiente de repositório remoto
- Precisa de um ambiente unificado
- Não quer ocupar a máquina local

Na App de desktop, se o local basta, use o local; se a tarefa for mais longa, mais remota ou precisar de ambiente unificado, considere Cloud.
